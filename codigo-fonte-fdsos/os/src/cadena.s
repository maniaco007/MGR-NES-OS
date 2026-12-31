; cadena.s — MGR NES OS: modo cadena. GPL-3.0-or-later.
;
; Este OS (EDFC/FDSOS.BIN y FDSOSX.BIN, el OpenFirmware v1.3.0-beta7 con estos cambios) no lo carga la BIOS: lo copia a la PRG-RAM el
; módulo de FDS del menu MGR (el OS de fábrica modificado) para lanzar lo que el de fábrica no sabe: un .fds con el núcleo
; abierto (EDFC/MAPS/248.RBF), los .nes de más de 512 KiB, UNIF, NSF/NSFe y los save states de los núcleos abiertos. El módulo
; deja cad_modo = 1, cad_clus y cad_tam (primer clúster y tamaño del archivo) en esta imagen y salta a
; $8000 como la BIOS. Sus archivos se llaman FDS* en EDFC para no pisar los de un OpenFirmware normal: FDSOS.BIN (OS.BIN),
; FDSOSX.BIN (OSX.BIN), FDSLANG.BIN (LANG.BIN), FDSNSF.BIN (NSFPLAY.BIN), FDSROUT.BIN (MAPROUT.BIN), MAPS/248.RBF (254) y
; 218.RBF (118): el 118 y el 254 de fábrica son otros.
;
;   frío            lanza el .fds (lanzar_cadena, l_error). Si no se puede, vuelve con A = L_* y el menu de este OS lo enseña;
;                   el siguiente RESET vuelve aquí y reinicia.
;   reset / vuelta  principal.s ya guardó el disco (fds_pend). Sin nada que enseñar, o con «Disco FDS guardado»,
;                   reinicia por la BIOS del cartucho, que vuelve a cargar el 255.RBF y el OS.BIN del menu MGR. Con un
;                   error al guardar, vuelve para que el menu lo enseñe (y el siguiente RESET reinicia).

;
; Los overlays se cargan en $7000-$7FFF del banco 8, donde el OS de fábrica guarda (RAM con pila) sus opciones (tema,
; idioma...) y el registro del último juego: sin ellos, al volver sale «Config. criada A7» y el tema de fábrica.
; cfg_guardar los copia aquí antes del primer overlay; cfg_devolver los repone antes de saltar al juego
; (así también valen si se apaga la consola) y antes de volver a la BIOS.
;   $7A40  registro del último juego (267 bytes; +10 = su nombre, acabado en 0): se deja vacío, salvo al lanzar un .nes
;          (cad_nes = 1): con él el menu MGR guarda la partida con pila de la PRG-RAM al volver, como si lo hubiera
;          lanzado él. El módulo de FDS también manda aquí los .nes de los núcleos abiertos, solo con «Salvar estado» en
;          Sí: este OS les pone los save states (ss.s), con las teclas y el idioma del menu MGR y el nombre del registro.
;          El overlay 4, que se queda durante el juego, deja libre $7A40-$7BA4 (n8os.cfg: OVL4B).
;   $7B4B  su firma 55 AA 00 FF, y las opciones con la suya, hasta $7BA4: se conserva

        .setcpu "6502"
        .include "os.inc"

        .export cad_modo, cad_clus, cad_tam, modo_cadena, cfg_guardar, cfg_devolver, cfg_opc, cad_nes, ss_pedidos, cad_opciones, nombre_cadena, cad_seguir
        .import tipo_arranque, lanzar_cadena, l_error, banco_marca
        .import opc_bits, opc_rst, opc_idi, partida_nombre, lfn_crudo, lfn_crudo_n, lfn_val
        .importzp pp

PILA_RAM = $0700                ; la rutina final va a la RAM de la CPU: al poner el reg 9 a 0 esta imagen desaparece

REG_JUEGO = $7A40
CFG       = $7B4B
CFG_N     = $7BA5 - CFG
MARCA_PT  = $6000               ; «N8SV» (partida.s)
OPC_SS    = $6131               ; N8OP +17 y +18 (ss.inc)

; En la ROM de la imagen, que es PRG-RAM: ESTADO y GRANDE están llenos. Como ellos, sobrevive a los resets y a la vuelta de un juego,
; y el módulo del menu MGR la copia entera (con ceros aquí) en cada lanzamiento.
        .segment "RODATA"
; Los escribe el módulo del menu MGR tras copiar esta imagen.
cad_modo:   .res 1              ; 0 = OS normal; 1 = lanzar el archivo de cad_clus al encender; 2 = ya lanzado
cad_clus:   .res 4              ; primer clúster del archivo
cad_tam:    .res 4              ; su tamaño en bytes
cfg_ok:     .res 1              ; 1 = cfg_copia vale (hay que devolverla)
cfg_copia:  .res CFG_N
cfg_opc     = cfg_copia + $7B9A - CFG   ; opciones del OS de fábrica: +3 bit 7 = inglés, +4 save states, +5 y +6 sus teclas
cad_nes:    .res 1              ; 1 = se lanzó un .nes: el registro vuelve a su sitio
cad_reg:    .res CFG - REG_JUEGO        ; copia del registro

        .segment "CODE"

; Con el banco 8 en la ventana (ovl_cargar). Una copia que ya vale no se toca: el banco 8 ya tiene un overlay encima.
cfg_guardar:
        lda     cad_modo
        beq     @fin
        lda     cfg_ok
        bne     @fin
        ldx     #CFG_N - 1
@c:     lda     CFG,x
        sta     cfg_copia,x
        dex
        bpl     @c
        ldx     #0
@r:     lda     REG_JUEGO,x             ; 256 + 11 = 267 bytes
        sta     cad_reg,x
        lda     CFG - 256,x
        sta     cad_reg + 11,x
        inx
        bne     @r
        inc     cfg_ok
@fin:   rts

cfg_devolver:
        lda     cfg_ok
        beq     @fin
        jsr     banco_marca
        ldx     #0
@r:     ldy     cad_nes                 ; Y = 0: vacío
        beq     :+
        ldy     cad_reg,x
:       tya
        sta     REG_JUEGO,x
        ldy     cad_nes
        beq     :+
        ldy     cad_reg + 11,x
:       tya
        sta     CFG - 256,x
        inx
        bne     @r
        ldx     #CFG_N - 1
@c:     lda     cfg_copia,x
        sta     CFG,x
        dex
        bpl     @c
        lda     #0
        sta     cfg_ok                  ; al final: un RESET a medias la vuelve a devolver
@fin:   rts

; Los juegos grandes: al seguir tras una parada (mj_ovl.s, que corre encima de esas opciones), otra vez a su sitio.
cad_seguir:
        jsr     cfg_devolver
        jmp     lfn_crudo               ; (T_RUT de mj_ovl.s)

; Z = 0 si el juego que se lanza quiere save states: «Save states» en Sí (N8OP +17, con +18 = su suma + $A5; opciones.s) o,
; en modo cadena, «Salvar estado» del menu MGR. Con el banco 8 en la ventana.
ss_pedidos:
        lda     cad_modo
        beq     @n8op
        lda     cfg_opc + 4
        rts
@n8op:  lda     OPC_SS
        cmp     #2
        bcs     @no
        tax
        adc     #$A5                    ; (acarreo = 0)
        cmp     OPC_SS + 1
        bne     @no
        txa
        rts
@no:    lda     #0
        rts

; Tras opc_cargar (principal.s): las opciones de un N8OP que hubiera no cuentan en modo cadena (con «RESET reinicia el juego» no
; se volvería al menu MGR); el idioma es el del menu MGR (bit 7 = inglés). En frío, además, fuera la marca de una partida
; UNIF de un apagado sin RESET: la PRG-RAM ya tiene la del juego que el menu MGR cargó después.
cad_opciones:
        lda     cad_modo
        beq     @fin
        ldx     #0
        stx     opc_bits
        stx     opc_rst
        jsr     banco_marca
        lda     cfg_ok
        bne     @copia
        lda     cfg_opc - cfg_copia + CFG + 3
        jmp     @idi
@copia: lda     cfg_opc + 3
@idi:   bmi     :+
        ldx     #2                      ; portugués (textos.py)
:       stx     opc_idi
        lda     tipo_arranque
        bne     @fin
        sta     MARCA_PT
@fin:   rts

; El nombre del juego, del registro del menu MGR (cad_reg +10, un byte por carácter, acabado en 0), a
; lfn_crudo, y con él pt_* (partida.s). Lo que no es ASCII, a «_».
nombre_cadena:
        jsr     banco_marca             ; (puede no haber corrido aún ningún overlay)
        jsr     cfg_guardar
        lda     #<lfn_crudo
        sta     pp
        lda     #>lfn_crudo
        sta     pp+1
        ldx     #0
@c:     lda     cad_reg + 10,x
        beq     @fin
        cmp     #' '
        bcc     @raro
        cmp     #'?'
        beq     @raro
        cmp     #$7F
        bcc     :+
@raro:  lda     #'_'
:       ldy     #0
        sta     (pp),y
        tya
        iny
        sta     (pp),y
        lda     pp
        clc
        adc     #2
        sta     pp
        bcc     :+
        inc     pp+1
:       inx
        cpx     #255
        bne     @c
@fin:   lda     #0                      ; $0000: fin del nombre
        tay
        sta     (pp),y
        iny
        sta     (pp),y
        sty     lfn_val
        lda     #20
        sta     lfn_crudo_n
        jmp     partida_nombre

; A = el mensaje que principal.s iba a enseñar al encender (msj_ini). Solo vuelve si hay que enseñar algo (A).
modo_cadena:
        ldx     tipo_arranque
        bne     @vuelta
        ldx     #0                      ; como lanzar_sel: sin NMI ni pantalla
        stx     PPUCTRL
        stx     PPUMASK
        ldx     #2                      ; ya lanzado: cualquier RESET de ahora en adelante vuelve al menu MGR
        stx     cad_modo
        jsr     lanzar_cadena           ; solo vuelve si falla (y falla: no deja el motivo en A)
        lda     l_error
        rts
@vuelta:
        cmp     #0
        beq     reiniciar
        cmp     #M_DISCO
        beq     reiniciar
        cmp     #M_GUARDADA             ; (la partida de un UNIF)
        beq     reiniciar
        cmp     #L_SINLANG              ; (el LANG.BIN de la tarjeta no es de este OS: da igual aquí)
        beq     reiniciar
        rts

; Vuelve a la BIOS del cartucho como al encender: reg 9 = 0 pone su flash en $8000-$FFFF y su vector RESET la arranca.
reiniciar:
        jsr     cfg_devolver
        sei
        lda     #0
        sta     PPUCTRL
        sta     PPUMASK
        ldx     #(fin_salto - salto - 1)
@c:     lda     salto,x
        sta     PILA_RAM,x
        dex
        bpl     @c
        jmp     PILA_RAM

salto:  lda     #9
        sta     REG_SEL
        lda     #0
        sta     REG_DAT
        jmp     ($FFFC)
fin_salto:
