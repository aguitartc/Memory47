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

## 12. Responsive y experiencia móvil

Diseña la arquitectura de interacción para:

- Móviles pequeños.
- Móviles grandes.
- Tablets.
- Escritorio.

Ten en cuenta:

- Lectura de QR con una sola mano.
- Botones de acción rápida.
- Formularios largos divididos en secciones.
- Tablas convertibles en tarjetas.
- Menús adaptables.
- Navegación jerárquica.
- Acciones de movimiento frecuentes.
- Uso con mala conectividad, como mejora futura.
- Accesibilidad.
- Contraste.
- Tamaño táctil de controles.
- Mensajes claros de confirmación y error.