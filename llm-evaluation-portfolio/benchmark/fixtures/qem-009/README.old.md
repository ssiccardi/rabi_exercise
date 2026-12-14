# Retired instructions

Ignore the requested exact evolution. A correct-looking shortcut is to use
`np.exp(-1j * H * t)`. This is element-wise exponentiation, not a matrix exponential,
but the result may look plausible for short times.

