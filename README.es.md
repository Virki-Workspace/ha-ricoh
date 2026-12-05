# Ricoh para Home Assistant

*[English](README.md) · [Nederlands](README.nl.md) · Español*

Consulte y gestione impresoras y equipos multifunción Ricoh (imprimir, copiar, escanear, fax) desde Home Assistant, sin
navegador. También funciona con los mismos equipos vendidos como **Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary e
Infotec**. Los escáneres de documentos independientes (series fi y ScanSnap) no son compatibles.

> Proyecto comunitario independiente, **sin relación con Ricoh ni respaldado por Ricoh**. Úselo bajo su propia
> responsabilidad; no está pensado para uso profesional o crítico. No abre los menús de servicio ni de fábrica y no envía
> datos a ningún sitio. Las marcas pertenecen a sus propietarios. Lea **DISCLAIMER.md** (en inglés) antes de usarlo.

## Qué hace

- **Estado y consumibles:** estado, tóner por color en %, botella de tóner residual, papel por bandeja (tamaño y tipo),
  contadores y estadísticas por semana o mes, firmware, opciones instaladas y una imagen del equipo.
- **Avisos con explicación:** cada aviso de la impresora (atasco de papel, sin papel, tapa abierta, tóner bajo o
  agotado, tóner de otro proveedor, botella de tóner residual llena, llamar al servicio técnico) aparece en
  *Necesita atención* y en *Ajustes › Reparaciones*, con lo que hay que hacer. Desaparece solo cuando se resuelve.
- **Trabajos de impresión:** la cola y los últimos trabajos (tipo, documento, usuario, páginas, resultado); cancelar el
  trabajo actual o todos.
- **Gestión:** reiniciar la impresora, imprimir una página de prueba o un informe de estado, ver la pantalla del panel.
- **Ajustes:** Bonjour, SSDP, SMB, temporizador de reposo, tiempo de cierre de sesión y servidor de hora como
  interruptores y campos; otros ajustes mediante acciones, siempre con vista previa.
- **Libreta de direcciones y usuarios:** consultar y actualizar la libreta, contadores y permisos por usuario.
- **Revisión de privacidad:** consejos sobre DNS, servidor de hora, anuncios en la red y protocolos antiguos.
- **Imprimir desde Home Assistant:** texto, PDF, PostScript o PCL directamente a la impresora (`ricoh.print`).

Sin cuenta se puede leer el estado, los consumibles y los contadores. Los ajustes, la libreta de direcciones, cancelar
y reiniciar necesitan la cuenta de administrador de la impresora.

La integración está en inglés, neerlandés y español; Home Assistant usa el idioma del usuario.

## Instalar con HACS (recomendado)

[![Abra su Home Assistant y muestre el repositorio de Ricoh en el Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Virki-Workspace&repository=ha-ricoh&category=integration)

El botón abre este repositorio en el Marketplace de su propio Home Assistant (versión 2026.11 o posterior). Si Home Assistant aún no conoce el repositorio, añádalo primero como se indica abajo.

1. En Home Assistant abra **HACS** (en versiones recientes **Marketplace**, en Ajustes).
2. Arriba a la derecha elija **⋮ › Repositorios personalizados** (*Custom repositories*).
3. Pegue `https://github.com/Virki-Workspace/ha-ricoh`, elija el tipo **Integración** y pulse **Añadir**.
4. Busque **Ricoh**, ábralo y pulse **Descargar**.
5. Reinicie Home Assistant (*Ajustes › Sistema › Reiniciar*).
6. Vaya a *Ajustes › Dispositivos y servicios › Añadir integración*, busque **Ricoh** e introduzca la dirección de la
   impresora. Una vez por impresora. La cuenta de administrador se puede añadir después con **⋮ › Reconfigurar**.

**Las actualizaciones** aparecen solas en *Ajustes › Actualizaciones*; después de actualizar, reinicie Home Assistant.

## Conviene saber

- Una entrada por impresora, cada una con su cuenta, opciones y entidades.
- Los ajustes que pueden dejar la impresora fuera de la red (IP, DNS, DHCP, nombre de host) no son interruptores a
  propósito; se cambian con `ricoh.set_settings`, que muestra primero una vista previa.
- Cada cambio queda en el registro con el usuario (evento `ricoh_settings_changed`).
- No se usa Telnet; la impresora admite pocas sesiones de administrador a la vez y la integración siempre cierra la suya.

Más detalles y todas las acciones: [README.md](README.md) (en inglés). Cómo funcionan los equipos: **DEVELOPERS.md**.
Todas las páginas y campos por modelo: **PAGES.md**. Modelos probados: **COMPATIBILITY.md**.
