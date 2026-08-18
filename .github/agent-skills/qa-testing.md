# Agent Skill: QA & Testing Strategy

## Reglas para Pruebas Backend (Pytest)
1. Escribe tests unitarios para los `services.py` en `tests/unit/`.
2. Escribe tests de integración para las llamadas API en `tests/integration/`.
3. Valida explícitamente las pruebas de prevención de ciclos en ubicaciones.

## Reglas para Pruebas Frontend (Cypress)
1. Coloca las e2e en `cypress/e2e/`.
2. Cubre los flujos críticos del MVP:
   - Login y selección de Workspace.
   - Creación de ubicación y objeto.
   - Asignación de ubicación a un objeto y verificación del historial.