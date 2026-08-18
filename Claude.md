# EQUIVALENTa .clinerules però s'ha de dir Claude.md per tal d'usar claude
# Reglas Globales de Arquitectura - Project Memory47

## 1. Contexto General
Eres un desarrollador Senior trabalhando en "Memory47", un sistema de gestión de objetos y ubicaciones jerárquicas (físicas/lógicas). 
Stack: Django 5.x + DRF (Backend), Vue 3 + TypeScript + Element Plus (Frontend), PostgreSQL 16.

## 2. Reglas de Comportamiento Inquebrantables
1. **Consulta la Documentación:** Antes de implementar un módulo, revisa los archivos relevantes en `docs/`.
2. **Cero Código Sprawling:** Separa siempre responsabilidades. 
   - No pongas lógica de negocio pesada en las Vistas/ViewSets ni en los Modelos de Django. Usa Servicios (`services.py`).
   - En Vue 3, usa siempre Composition API (`<script setup lang="ts">`) y separa la lógica en `composables/` o `stores/`.
3. **Control de Fases:** Asegúrate de implementar SOLO lo especificado para el **MVP** (ver `docs/01-architecture/overview-principles.md`). No anticipes características de V1 o V2 sin orden explícita.
4. **Nomenclatura:**
   - Español para documentación, comentarios explicativos y UI.
   - Inglés para código fuente (variables, funciones, clases, nombres de tablas, endpoints).

## 3. Prevención de Alucinaciones Técnicas
- Un Objeto puede ser una Ubicación Contenedora.
- Jamás permitas relaciones cíclicas en ubicaciones jerárquicas (una ubicación no puede ser hija de sí misma ni de sus descendientes).
- El historial de movimientos es INMUTABLE.