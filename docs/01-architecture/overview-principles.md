## 1. Objetivo de la aplicación

La aplicación debe permitir registrar, organizar, localizar, consultar y mantener información sobre objetos físicos y/o lógicos.

Debe ser válida para:

- Uso doméstico.
- Pequeños negocios.
- Profesionales autónomos.
- Oficinas, talleres, almacenes o trasteros.
- Cualquier contexto en el que sea necesario conocer qué objetos existen, dónde están y qué historial han tenido.

La aplicación debe permitir que un objeto pueda ser también una ubicación contenedora. Por ejemplo:

- Trastero.
  - Armario.
    - Estantería.
      - Caja de plástico.
        - Caja de zapatos.
          - Cables.
          - Documentación.
          - Herramientas.

## 2. Stack tecnológico obligatorio

Diseña la solución utilizando exclusivamente este stack principal:

### Backend

- Django 5.x.
- Django REST Framework.
- PostgreSQL 16.
- Autenticación y autorización compatibles con Django.
- API REST versionada.
- Arquitectura modular basada en aplicaciones Django.
- Sistema preparado para almacenamiento local o almacenamiento de objetos para imágenes, facturas y documentos.

### Frontend

- Vue 3.
- Composition API.
- TypeScript.
- Vue Router.
- Pinia.
- Element Plus.
- Interfaz responsive y mobile-first.
- Soporte para lectura de códigos QR desde dispositivos móviles.
- PWA opcionalmente preparada para una futura evolución.

## 3. Restricciones de la respuesta

Debes cumplir estrictamente lo siguiente:

- No escribas código fuente.
- No incluyas cronogramas.
- No incluyas estimaciones de tiempo.
- No incluyas instrucciones detalladas de instalación.
- No describas despliegues complejos.
- No propongas microservicios.
- No conviertas el sistema en una arquitectura innecesariamente compleja.
- No mezcles responsabilidades entre módulos.
- Utiliza nombres de aplicaciones, módulos y componentes claros y coherentes.
- Explica las decisiones arquitectónicas importantes.
- Diferencia claramente entre MVP, Versión 1 y Versión 2.
- Mantén una arquitectura preparada para crecer sin implementar desde el principio funcionalidades avanzadas.

## 15. MVP, Versión 1 y Versión 2

Separa claramente las funcionalidades en tres fases.

### MVP

Debe incluir únicamente lo esencial para disponer de una aplicación funcional:

- Usuarios básicos.
- Objetos.
- Ubicaciones jerárquicas.
- Objetos contenedores.
- Ubicación actual.
- Historial básico de movimientos.
- Estados de objeto.
- Tags.
- Imágenes.
- Datos básicos de compra.
- Cálculo sencillo de amortización.
- Adjuntar tiquets o facturas.
- QR para objetos y ubicaciones.
- Lectura de QR.
- Búsqueda básica.
- Árbol jerárquico.
- Listados con ordenación.
- Exportación básica.
- Eventos esenciales.
- Exportación `.ics` básica.
- Interfaz responsive.
- Importación inicial desde CSV.

### Versión 1

Incluye funcionalidades que mejoran el uso diario:

- Roles y permisos.
- Espacios de trabajo.
- Categorías configurables.
- Tipos de eventos configurables.
- Galería de imágenes.
- Historial completo de cambios.
- Filtros avanzados.
- Exportaciones CSV, XLSX y PDF.
- Generación de etiquetas QR.
- Impresión de hojas de etiquetas.
- Mejoras de navegación móvil.
- Panel de indicadores.
- Búsquedas guardadas.
- Registro de auditoría.
- Gestión avanzada de documentos.
- Eventos de mantenimiento.


### Versión 2

Incluye capacidades avanzadas y profesionales:

- Multiusuario avanzado.
- Multiempresa o multiámbito.
- Invitaciones y colaboración.
- PWA.
- Funcionamiento parcial sin conexión.
- Sincronización.
- Notificaciones.
- Recordatorios de mantenimiento.
- Amortización avanzada.
- Valor de mercado.
- Inventarios periódicos.
- Escaneo masivo de QR.
- Importación y exportación completa.
- Integraciones con calendarios.
- API pública.
- Automatizaciones.
- Informes avanzados.
- Historial de auditoría ampliado.
- Soporte para códigos de barras.
- Integración futura con almacenamiento externo.

Justifica por qué cada funcionalidad pertenece a cada fase.

## 16. Estructura final solicitada

Entrega la respuesta con esta estructura:

1. Resumen de la solución.
2. Principios arquitectónicos.
3. Arquitectura general del proyecto.
4. Jerarquía de aplicaciones Django.
5. Entidades y relaciones funcionales.
6. Organización de la API REST.
7. Estructura del frontend Vue.
8. Vistas y componentes.
9. Stores de Pinia.
10. Flujo de lectura y generación de QR.
11. Búsqueda, árbol y exportaciones.
12. Seguridad y permisos.
13. Estrategia de testing.
14. División entre MVP, Versión 1 y Versión 2.
15. Riesgos y decisiones pendientes.

Usa tablas cuando ayuden a comparar módulos o fases. Mantén una nomenclatura consistente en español para la explicación y en inglés para los nombres técnicos de aplicaciones, carpetas, modelos y componentes.