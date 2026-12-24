; cadena.s — MGR NES OS: modo cadena. GPL-3.0-or-later.
;
; Este OS (EDFC/FDSOS.BIN, el OpenFirmware v1.2.0 con estos cambios) no lo carga la BIOS: lo copia a la PRG-RAM el
; módulo de FDS del menu MGR (el OS de fábrica modificado) cuando se abre un .fds y hay EDFC/DISKSYS.ROM, para lanzarlo
; con el núcleo FDS abierto (EDFC/MAPS/248.RBF) en los cartuchos en que el 254.RBF de fábrica no carga. El módulo deja
; cad_modo = 1 y cad_clus = primer clúster del .fds en la zona de estado (arranque.s) y salta a $8000 como la BIOS.
;
;   frío            lanza el .fds (lanzar_cadena). Si no se puede, vuelve con A = L_* y el menu de este OS lo enseña;
;                   el siguiente RESET vuelve aquí y reinicia.
;   reset / vuelta  principal.s ya guardó el disco (fds_pend). Sin nada que enseñar, o con «Disco FDS guardado»,
;                   reinicia por la BIOS del cartucho, que vuelve a cargar el 255.RBF y el OS.BIN del menu MGR. Con un
;                   error al guardar, vuelve para que el menu lo enseñe (y el siguiente RESET reinicia).

;
; Los overlays se cargan en $7000-$7FFF del banco 8, donde el OS de fábrica guarda (RAM con pila) sus opciones (tema,
; idioma...) y el registro del último juego: sin ellos, al volver sale «Config. criada A7» y el tema de fábrica.
; cfg_guardar los copia a la zona de estado antes del primer overlay; cfg_devolver los repone antes de saltar al juego
; (así también valen si se apaga la consola) y antes de volver a la BIOS.
;   $7A40  registro del último juego (267 bytes): se deja vacío
;   $7B4B  su firma 55 AA 00 FF, y las opciones con la suya, hasta $7BA4: se conserva

        .setcpu "6502"
        .include "os.inc"

        .export modo_cadena, cfg_guardar, cfg_devolver
        .import cad_modo, tipo_arranque, lanzar_cadena, banco_marca

PILA_RAM = $0700                ; la rutina final va a la RAM de la CPU: al poner el reg 9 a 0 esta imagen desaparece

REG_JUEGO = $7A40
CFG       = $7B4B
CFG_N     = $7BA5 - CFG

        .segment "ESTADO"
cfg_ok:     .res 1              ; 1 = cfg_copia vale (hay que devolverla)
cfg_copia:  .res CFG_N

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
        inc     cfg_ok
@fin:   rts

cfg_devolver:
        lda     cfg_ok
        beq     @fin
        jsr     banco_marca
        lda     #0
        tax
@r:     sta     REG_JUEGO,x             ; 256 + 11 = 267 bytes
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

; A = el mensaje que principal.s iba a enseñar al encender (msj_ini). Solo vuelve si hay que enseñar algo (A).
modo_cadena:
        ldx     tipo_arranque
        bne     @vuelta
        ldx     #0                      ; como lanzar_sel: sin NMI ni pantalla
        stx     PPUCTRL
        stx     PPUMASK
        ldx     #2                      ; ya lanzado: cualquier RESET de ahora en adelante vuelve al menu MGR
        stx     cad_modo
        jmp     lanzar_cadena           ; solo vuelve si falla: A = L_*
@vuelta:
        cmp     #0
        beq     reiniciar
        cmp     #M_DISCO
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
