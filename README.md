# Ecuación Diferencial Separable — Método de Euler

> Solución analítica y aproximación numérica de una ODE separable usando el Método de Euler explícito.

---

## 📐 Planteamiento del problema

Se considera la siguiente **ecuación diferencial ordinaria (ODE) separable** con condición inicial:

$$\frac{dy}{dt} = -2y, \qquad y(0) = 1, \qquad t \in [0,\, 1]$$

Esta ecuación modela, por ejemplo, el **decaimiento exponencial** (poblaciones, temperatura, carga eléctrica, etc.).

---

## ✏️ Solución analítica — Separación de variables

El método de separación de variables consiste en reagrupar los términos de forma que cada variable quede en un lado de la ecuación antes de integrar.

### Paso 1 — Separar variables

$$\frac{dy}{y} = -2\, dt$$

### Paso 2 — Integrar ambos lados

$$\int \frac{dy}{y} = \int -2\, dt$$

$$\ln|y| = -2t + C$$

### Paso 3 — Despejar $y$

$$y = e^C \cdot e^{-2t} = A\, e^{-2t}$$

### Paso 4 — Aplicar la condición inicial $y(0) = 1$

$$1 = A\, e^{0} \implies A = 1$$

### ✅ Solución exacta

$$\boxed{y(t) = e^{-2t}}$$

---

## 🔢 Método de Euler (aproximación numérica)

El **Método de Euler explícito** aproxima la solución avanzando en pasos de tamaño $h$ usando la derivada evaluada en el punto actual:

$$y_{n+1} = y_n + h \cdot f(t_n,\, y_n)$$

donde $f(t, y) = -2y$ en este caso.

### Parámetros utilizados

| Parámetro | Valor |
|-----------|-------|
| Intervalo | $t \in [0,\, 1]$ |
| Paso $h$ | $0.2$ |
| Condición inicial | $y(0) = 1$ |
| Número de pasos | $5$ |

### Tabla de resultados

| $t$ | $y_{\text{Euler}}$ | $y_{\text{exacta}}$ | Error absoluto |
|-----|-------------------|---------------------|----------------|
| 0.0 | 1.00000000 | 1.00000000 | 0.00000000 |
| 0.2 | 0.60000000 | 0.67032005 | 0.07032005 |
| 0.4 | 0.36000000 | 0.44932896 | 0.08932896 |
| 0.6 | 0.21600000 | 0.30119421 | 0.08519421 |
| 0.8 | 0.12960000 | 0.20189652 | 0.07229652 |
| 1.0 | 0.07776000 | 0.13533528 | 0.05757528 |

> El error crece porque el Método de Euler es de **orden 1**: el error global es $O(h)$. Con un $h$ más pequeño el error disminuye proporcionalmente.

---

## 📊 Visualización

El script genera automáticamente la gráfica `resultado.png` con:

- La **curva exacta** $y = e^{-2t}$ en azul.
- Los **puntos de Euler** conectados con línea discontinua en coral.
- Las **líneas de error vertical** en cada paso.
- Un **diagrama de barras** del error absoluto por paso.

![Resultado](resultado.png)

---

## 🚀 Cómo ejecutar

### Requisitos

```bash
pip install numpy matplotlib
```

### Ejecución

```bash
python euler_method.py
```

La salida en consola muestra:

1. Los pasos de la solución analítica.
2. La tabla comparativa Euler vs. exacta.
3. El error máximo y medio.
4. La gráfica (y la guarda como `resultado.png`).

---

## 📁 Estructura del repositorio

```
euler-ode/
├── euler_method.py   # Código principal
├── resultado.png     # Gráfica generada
└── README.md         # Este archivo
```

---

## 🧠 Conceptos clave

| Concepto | Descripción |
|----------|-------------|
| ODE separable | Ecuación donde $f(t,y) = g(t)\cdot h(y)$; se puede integrar directamente |
| Condición inicial | Valor $y(t_0) = y_0$ que fija la constante de integración $A$ |
| Método de Euler | Esquema numérico explícito de orden 1; simple pero acumula error |
| Error de truncamiento local | $O(h^2)$ por paso → error global $O(h)$ |

---

## 📚 Referencias

- Burden, R. L. & Faires, J. D. — *Numerical Analysis*, 10ª ed., Cengage, 2015.
- Simmons, G. F. — *Differential Equations with Applications*, McGraw-Hill, 1991.
- Atkinson, K. — *An Introduction to Numerical Analysis*, Wiley, 1989.

---

*Elaborado como ejercicio académico de métodos numéricos.*
