"""Reference implementation for QEM-011 mutation testing."""

from __future__ import annotations

import numpy as np
from scipy.linalg import expm

SIGMA_X = np.array([[0, 1], [1, 0]], dtype=complex)
SIGMA_Z = np.array([[1, 0], [0, -1]], dtype=complex)
KET_0 = np.array([1.0, 0.0], dtype=complex)


def population_one(times, omega0=1.0, omega=0.7, drive=0.16):
    """Evolve exp(-i H t) for a constant rotating-frame Hamiltonian.

    This intentionally small reference model keeps H constant after the task's
    approximating transformation:

        H = -(omega0-omega)/2 sigma_z + drive sigma_x.
    """
    t = np.asarray(times, dtype=float)
    delta = omega0 - omega
    hamiltonian = -0.5 * delta * SIGMA_Z + drive * SIGMA_X
    states = np.array([expm(-1j * hamiltonian * ti) @ KET_0 for ti in t])
    return np.abs(states[:, 1]) ** 2

