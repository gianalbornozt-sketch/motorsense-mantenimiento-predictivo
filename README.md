# motorsense-mantenimiento-predictivo
Sistema inteligente de monitoreo y mantenimiento predictivo de motores eléctricos mediante ESP32, sensores IoT, aprendizaje automático y métodos numéricos.
# ⚡ MOTORSENSE
### Sistema de monitoreo y mantenimiento predictivo de motores eléctricos

## 1. Introducción

**MOTORSENSE** es un proyecto académico enfocado en el desarrollo de un sistema inteligente de monitoreo y mantenimiento predictivo para motores eléctricos monofásicos.

El sistema permite supervisar el comportamiento de un motor mediante sensores que registran tres variables principales: vibración, temperatura y corriente eléctrica.

A través de un microcontrolador ESP32, los datos obtenidos son procesados y enviados mediante conexión Wi-Fi hacia un panel de monitoreo desarrollado en Python, donde se aplican algoritmos de aprendizaje automático y métodos numéricos para identificar condiciones anormales y analizar tendencias de funcionamiento.

El objetivo es facilitar la detección temprana de posibles anomalías y contribuir a un mantenimiento más oportuno del motor.

## 2. Integrantes

Proyecto desarrollado por:

- **Espinoza Quispe Anthony**
- **Albornoz Tamayo Gian Carlos**
- **Palomino Ccopa Khevyn Jahir**
- **Mendoza Sanchez Jose Fabian**

## 3. Materiales y componentes

Para la implementación del prototipo se utilizaron los siguientes componentes:

| Componente | Función |
|---|---|
| ESP32 | Procesamiento y comunicación inalámbrica. |
| Sensor SW-420 | Detección de vibraciones. |
| Sensor LM35 | Medición de temperatura. |
| Sensor ACS712 (5 A) | Medición de corriente eléctrica. |
| Pantalla LCD 16×2 I2C | Visualización de información. |
| LED verde | Indicador de estado normal. |
| LED amarillo | Indicador de advertencia. |
| LED rojo | Indicador de estado crítico. |
| Buzzer piezoeléctrico | Generación de alertas sonoras. |
| Protoboard y cables jumper | Conexión de los componentes. |
| Motor AC monofásico | Equipo sometido a monitoreo. |

## 4. Métodos empleados

El proyecto integra diferentes métodos matemáticos y computacionales para analizar las mediciones obtenidas por los sensores.

### 4.1. Evaluación mediante umbrales

Permite comparar las mediciones con límites establecidos para identificar tres estados de funcionamiento:

- **NORMAL:** funcionamiento dentro de los parámetros establecidos.
- **WARNING:** detección de valores que superan los límites de advertencia.
- **CRITICAL:** detección de valores que superan los límites críticos.

### 4.2. Random Forest

Se utiliza un algoritmo de aprendizaje automático supervisado compuesto por 100 árboles de decisión. Analiza las variables de vibración, temperatura y corriente para clasificar el estado de funcionamiento del motor.

### 4.3. Regresión lineal por mínimos cuadrados

Permite analizar la tendencia de las variables mediante el ajuste de una recta matemática a las últimas diez mediciones de cada sensor.

### 4.4. Extrapolación lineal

A partir de la recta calculada se proyectan diez valores futuros por variable. Considerando un intervalo de adquisición de dos segundos, se obtiene un horizonte aproximado de veinte segundos.

## 5. Esquemático del sistema

### 5.1. Diagrama general de funcionamiento

El sistema sigue el siguiente proceso:

```mermaid
flowchart TD
    A["Motor eléctrico AC"] --> B["Sensores"]
    B --> C["ESP32"]
    C --> D["Procesamiento y umbrales"]
    D --> E["Alertas locales"]
    C --> F["Comunicación Wi-Fi"]
    F --> G["Panel de monitoreo Python"]
    G --> H["Random Forest"]
    G --> I["Regresión lineal"]
    I --> J["Extrapolación"]
    H --> K["Clasificación del estado"]
    J --> K
```

### 5.2. Esquemático de conexiones electrónicas

En este apartado se incorporará el diagrama de conexiones del ESP32 con los sensores, indicadores LED, pantalla LCD y buzzer utilizados en el prototipo.

### 5.3. Implementación del prototipo

Se incluirán fotografías del montaje físico, distribución de los componentes electrónicos y conexión del sistema al motor eléctrico.

---

**MOTORSENSE | Ingeniería aplicada al monitoreo inteligente de motores eléctricos.**
