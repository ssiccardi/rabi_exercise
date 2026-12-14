"""Deliberate distractor: do not use for QEM-009."""

import numpy as np


def wrong_solution(H, psi0, t):
    # Wrong: this exponentiates each matrix element independently.
    return np.exp(-1j * H * t) @ psi0

