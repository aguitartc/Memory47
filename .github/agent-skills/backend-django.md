# Agent Skill: Backend Django & DRF Specialist

## Patrón de Capas para Backend
Cuando crees o edites código en `backend/`, respeta esta estructura por aplicación:

```text
app_name/
├── models.py       # Solo definiciones de tablas, campos, str y dunder methods.
├── services.py     # Lógica de negocio (ej. mover objeto, calcular amortización, validar ciclos).
├── selectors.py    # Consultas complejas a base de datos / Querysets optimizados.
├── serializers.py  # Mapeo y validación de entrada/salida para la API REST.
├── views.py        # ViewSets de DRF limpios, delegan a services y selectors.
├── permissions.py  # Permisos personalizados por Workspace/Rol.
└── urls.py         # Rutas exponiendo la API v1.