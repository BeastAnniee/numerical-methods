# Numerical Methods

A collection of Python scripts to practice and apply numerical methods across topics such as numerical integration, ODE solving, linear algebra (matrix inverse, eigenvalues), and simple physics calculations. Intended for educational use and basic applications in engineering and science.

## Requirements

- Python 3.10 or newer
- Packages: see `requirements.txt`

Recommended installation in a virtual environment:

```bash
python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate
pip install -r requirements.txt
```

## Project structure

```
numerical-methods/
├─ src/
│  ├─ algebra_lineal_gauss_jordan_inversa.py
│  ├─ algebra_lineal_eigenvalores_potencia.py
│  ├─ eigenvalores_metodo_qr_frecuencias.py
│  ├─ eigenvalores_metodo_potencias_frecuencias.py
│  ├─ eigenvalores_metodos_potencia_variantes.py
│  ├─ integracion_area_entre_curvas.py
│  ├─ integracion_trapecios_normal_gaussiana.py
│  ├─ integracion_doble_trapecios_gradiente.py
│  ├─ integracion_intervalos_desiguales_singularidades.py
│  ├─ odes_runge_kutta4_cohete_agua.py
│  └─ campo_a_potencial_piecewise.py
├─ requirements.txt
└─ README.md
```

## Quick start

Each script under `src/` can be executed independently. Examples:

```bash
# Matrix inverse via Gauss–Jordan with partial pivoting
python .\src\algebra_lineal_gauss_jordan_inversa.py

# Power / QR method for eigenvalues (depending on the script)
python .\src\eigenvalores_metodo_qr_frecuencias.py

# Integration: area between curves or normal distribution with trapezoids
python .\src\integracion_area_entre_curvas.py
python .\src\integracion_trapecios_normal_gaussiana.py

# ODEs: water-rocket dynamics (RK4)
python .\src\odes_runge_kutta4_cohete_agua.py
```

Some scripts are interactive (ask for parameters on the console) and/or produce plots.

## Dependencies

Minimum set detected across scripts:

- `numpy`
- `matplotlib`

Install with:

```bash
pip install -r requirements.txt
```

## Implementation notes

- Partial pivoting and basic validations were added to `algebra_lineal_gauss_jordan_inversa.py` for improved numerical stability.
- Work is in progress to separate computational logic from I/O and plotting to improve testing and reuse.
- Some eigenvalue methods include variants (power, inverse/shifted power, QR) with examples.

## Contributing / Development

Suggested improvements:

- Add simple unit tests (e.g., known integrals and small matrices).
- Document physical assumptions in the water-rocket model and guard against non-physical domains.
- Standardize error messages and input validations (intervals, number of subintervals, Simpson requirements, etc.).

## License

MIT LICENSE
