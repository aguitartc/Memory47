## 5. Arquitectura backend Django

Define una estructura modular basada en aplicaciones Django y explica la responsabilidad de cada aplicación.

Como punto de partida, evalúa y organiza módulos similares a los siguientes:

- `core`
- `accounts`
- `workspaces`
- `locations`
- `inventory`
- `events`
- `attachments`
- `qr_codes`
- `depreciation`
- `search`
- `exports`
- `audit`

Puedes modificar esta propuesta si existe una división mejor, pero debes justificarlo.

Para cada aplicación Django, especifica:

- Responsabilidad funcional.
- Modelos principales.
- Servicios de dominio.
- Serializadores.
- ViewSets o endpoints principales.
- URLs.
- Permisos.
- Tareas de administración.
- Señales, si realmente son necesarias.
- Dependencias con otras aplicaciones.
- Qué funcionalidades pertenecen al MVP, Versión 1 o Versión 2.

Evita colocar toda la lógica en los modelos o en las vistas. Propón una separación clara entre:

- Modelos.
- Serializadores.
- Servicios de aplicación.
- Consultas.
- Validadores.
- Permisos.
- Interfaces de API.
- Tareas asíncronas futuras.