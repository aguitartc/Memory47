### Skill de Frontend

```markdown
# Agent Skill: Frontend Vue 3 & TypeScript Specialist

## Reglas de Componentes y Estado
1. **Componentes Element Plus:** Usa los componentes nativos de Element Plus (`ElTree`, `ElTable`, `ElDialog`, `ElSelect`) en lugar de recrear controles UI propios.
2. **TypeScript Estricto:** Define interfaces explícitas para todas las entidades en `frontend/src/types/`. No uses `any`.
3. **Stores de Pinia:**
   - Un store no debe realizar manipulación directa del DOM.
   - Centraliza las llamadas API dentro de las `actions` del store utilizando servicios de `src/services/`.
4. **Mobile First:** Asegúrate de que las vistas principales adapten las tablas a tarjetas (`ElCard`) en pantallas de menos de 768px.