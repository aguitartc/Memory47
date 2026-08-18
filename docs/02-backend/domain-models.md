# Model de Dades i Persistència (PostgreSQL 16)

Tota la capa de persistència de Memory47 s'executa sobre PostgreSQL 16[cite: 1]. 
Queda absolutament prohibit l'ús de SQLite, fins i tot en entorns de desenvolupament local, per garantir la compatibilitat amb cerques complexes i CTEs jeràrquiques[cite: 1].

## 4. Funcionalidades principales

La aplicación debe contemplar las siguientes capacidades.

### 4.1 Gestión de objetos

Cada objeto debe poder tener:

- Nombre.
- Código identificativo interno.
- Código QR único.
- Tipo o categoría.
- Imagen principal.
- Galería de imágenes opcional.
- Tags.
- Descripción.
- Fecha de compra.
- Precio de compra.
- Moneda.
- Lugar o proveedor de compra.
- Número de factura o referencia de compra.
- Factura, tiquet u otros documentos adjuntos.
- Estado actual:
  - En posesión.
  - Vendido.
  - Donado.
  - Tirado a la basura.
  - Perdido.
  - Prestado.
  - Otro estado configurable.
- Fecha del cambio de estado.
- Descripción libre del destino del objeto.
- Ubicación actual.
- Historial de ubicaciones.
- Fecha de creación.
- Fecha de modificación.
- Usuario responsable de la última modificación.
- Valor actual calculado mediante amortización.

Debe distinguirse conceptualmente entre:

- Objetos normales.
- Objetos que actúan como ubicaciones contenedoras.
- Ubicaciones independientes que no son objetos físicos, como una habitación, una zona o un espacio lógico.

### 4.2 Gestión de ubicaciones

La aplicación debe permitir crear ubicaciones jerárquicas y relacionadas entre ellas.

Una ubicación puede estar dentro de otra ubicación.

Ejemplos:

- Vivienda.
  - Garaje.
    - Armario A.
      - Balda 1.
        - Caja herramientas.

- Empresa.
  - Oficina.
    - Archivador.
      - Cajón 2.

Cada ubicación debe poder tener:

- Nombre.
- Código identificativo.
- Código QR único.
- Tipo de ubicación.
- Descripción.
- Imagen.
- Ubicación padre.
- Ubicaciones hijas.
- Objetos contenidos.
- Fecha de creación.
- Fecha de modificación.
- Estado activo o archivado.
- Usuario responsable.
- Reglas opcionales de nomenclatura o codificación.

También debe poder existir una relación entre una ubicación y un objeto que actúa como contenedor. Por ejemplo, un armario registrado como objeto puede contener estanterías o cajas.

### 4.3 Historial de localización

La aplicación debe guardar el historial completo de ubicaciones de cada objeto.

Cada movimiento debe registrar:

- Objeto.
- Ubicación anterior.
- Nueva ubicación.
- Fecha y hora.
- Responsable.
- Evento relacionado.
- Comentario libre.
- Motivo del traslado, si procede.

La ubicación actual no debe sustituir al historial. Debe mantenerse como dato consultable y optimizado, mientras que los movimientos deben conservarse como registros históricos inmutables o auditables.

### 4.4 Gestión de eventos

La aplicación debe mantener la relación entre objetos, ubicaciones y eventos.

Cada evento debe contener:

- Fecha y hora.
- Tipo de evento.
- Objeto relacionado.
- Ubicación relacionada, cuando corresponda.
- Responsable.
- Descripción libre.
- Documentos o imágenes adjuntos opcionales.
- Fecha de creación.
- Usuario que registró el evento.

Debe poder existir eventos sin objeto asociado

Debe incluir inicialmente estos tipos:

- Compra.
- Cambio de ubicación.
- Venta.
- Donación.
- Tirado a la basura.
- Pérdida.
- Préstamo.
- Devolución.
- Revisión.
- Mantenimiento.
- Otro evento configurable.

Los tipos de evento deben diseñarse para poder ampliarse desde la aplicación, sin tener que modificar la arquitectura principal.

### 4.5 Amortización y valor actual

La aplicación debe calcular el valor actual de un objeto a partir de:

- Precio de compra.
- Fecha de compra.
- Método de amortización.
- Vida útil.
- Fecha de cálculo.
- Valor residual opcional.
- Estado del objeto.

La arquitectura debe permitir inicialmente un método sencillo y comprensible, por ejemplo:

- Amortización lineal.

Debe contemplarse la posibilidad de incorporar posteriormente:

- Métodos de amortización configurables.
- Vida útil por categoría.
- Valor residual.
- Revalorizaciones o depreciaciones manuales.
- Diferenciación entre valor contable y valor estimado de mercado.

Si el objeto ya no está en posesión, el cálculo debe reflejar su estado y conservar el valor histórico calculado cuando sea necesario.

### 4.6 Documentos y archivos

La aplicación debe permitir asociar archivos a objetos y eventos:

- Tiquets.
- Facturas.
- Garantías.
- Manuales.
- Fotografías.
- Documentos de mantenimiento.
- Documentos relacionados con ventas o donaciones.

Debe contemplar:

- Metadatos del archivo.
- Tipo MIME.
- Tamaño.
- Fecha de subida.
- Usuario que lo subió.
- Relación con objeto, ubicación o evento.
- Eliminación lógica.
- Control básico de permisos.

### 4.7 Códigos QR

Cada objeto y ubicación debe tener un código QR único.

El sistema debe permitir:

- Generar el código QR.
- Visualizarlo.
- Descargarlo.
- Imprimirlo.
- Generar etiquetas individuales.
- Generar hojas de etiquetas.
- Regenerarlo si se invalida.
- Mantener el código histórico si fuese necesario.
- Resolver el QR mediante una URL o identificador seguro.

Al leer un QR de un objeto, debe mostrarse:

- Ficha del objeto.
- Imagen.
- Estado.
- Ubicación actual.
- Historial relevante.
- Eventos relacionados.
- Documentos autorizados.
- Acciones para redefinir la ubicación, seleccionandola entre las disponibles, pudiendo navegar por las ubicaciones.

Al leer un QR de una ubicación, debe mostrarse:

- Ficha de la ubicación.
- Objetos contenidos directamente.
- Sububicaciones.
- Contenido descendiente.
- Acciones para registrar un nuevo movimiento.
- Acciones para añadir objetos o ubicaciones.

La lectura debe funcionar desde móviles y debe contemplar:

- Cámara del dispositivo.
- Introducción manual del código.
- Gestión de permisos de cámara.
- Errores de lectura.
- QR inexistente o desactivado.
- Usuario no autorizado.

### 4.8 Consultas y búsquedas

La aplicación debe permitir:

- Buscar objetos por nombre.
- Buscar por código.
- Buscar por tags.
- Buscar por descripción.
- Buscar por ubicación.
- Buscar por estado.
- Buscar por categoría.
- Buscar por proveedor.
- Buscar por fechas.
- Buscar por eventos.
- Buscar objetos sin ubicación.
- Buscar ubicaciones vacías.
- Buscar objetos cuyo valor supere un importe.
- Buscar objetos modificados recientemente.

Debe incluir filtros combinables, paginación, ordenación y posibilidad de guardar búsquedas frecuentes en versiones posteriores.

### 4.9 Árbol jerárquico

Debe existir una vista de árbol navegable que permita:

- Mostrar la jerarquía completa.
- Plegar y desplegar nodos.
- Ver ubicaciones y objetos.
- Diferenciar visualmente objetos y ubicaciones.
- Mostrar contadores de contenido.
- Acceder a la ficha desde cualquier nodo.
- Buscar dentro del árbol.
- Expandir una rama concreta.
- Mostrar el camino completo desde la raíz.
- Gestionar jerarquías grandes mediante carga progresiva.

Debe contemplarse la existencia de varias raíces, por ejemplo:

- Vivienda.
- Trastero.
- Oficina.
- Vehículo.
- Almacén.

### 4.10 Listados y exportaciones

Los listados deben permitir ordenar por cualquier campo visible, como:

- Nombre.
- Código.
- Fecha de compra.
- Fecha de modificación.
- Estado.
- Ubicación.
- Categoría.
- Valor actual.
- Fecha del último evento.

Debe permitirse, seleccionr un subconjunto de campos y:

- Exportar CSV.
- Exportar XLSX.
- Generar PDF.
- Generar listados imprimibles.
- Exportar la estructura de una ubicación.
- Exportar el inventario completo o filtrado.
- Exportar eventos seleccionados.
- Exportar información compatible con copias de seguridad en versiones posteriores.

### 4.11 Exportación de eventos a calendario

La aplicación debe generar archivos `.ics` a partir de eventos seleccionados.

Debe contemplar:

- Exportación de un evento.
- Exportación de varios eventos.
- Exportación filtrada por objeto.
- Exportación filtrada por rango de fechas.
- Título del evento.
- Fecha y hora.
- Descripción.
- Ubicación.
- Responsable.
- Identificador único del evento.
- Compatibilidad razonable con calendarios habituales.

### 4.12 Cambio de ubicación de múltiples objetos
- Se debe poder seleccionar múltiples objetos, ya sea despues de haber navegado por el arbol o haber hecho una búsqueda y bien cambiarles la ubicación o generar un evento común como "vender", "tirar a la basura",...

## 6. Modelo funcional y relaciones

Describe las entidades principales y sus relaciones.

Como mínimo, analiza:

- Usuario.
- Espacio de trabajo o ámbito de inventario.
- Objeto.
- Ubicación.
- Relación de contención.
- Historial de ubicación.
- Evento.
- Tipo de evento.
- Tag.
- Categoría.
- Archivo adjunto.
- Código QR.
- Regla de amortización.
- Registro de auditoría.

Explica especialmente:

- Cómo se representa una ubicación jerárquica.
- Cómo se representa un objeto que también es contenedor.
- Cómo se evita que una ubicación sea hija de sí misma.
- Cómo se evita crear ciclos.
- Cómo se registra la ubicación actual.
- Cómo se conserva el historial.
- Cómo se gestionan objetos sin ubicación.
- Cómo se gestionan objetos vendidos, donados o eliminados.
- Cómo se relacionan los eventos con objetos y ubicaciones.

No escribas código, pero indica las restricciones e invariantes de negocio que deberán cumplirse.
