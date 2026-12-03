"""Exact-Q audit for arXiv:2612.02679 (Pranav Venkata Konda):
Identifiability of LLaMA-style decoders up to gauge group:
exact RMSNorm positive-scaling gauge invariance & orthogonal residual-stream
frame-change inner-product invariance."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. RMSNorm squared-output invariance under scaling x -> c*x (c = 7/3)
    x1, x2 = Fraction(3, 2), Fraction(-5, 4)
    c = Fraction(7, 3)
    rms_orig = (x1**2) / ((x1**2 + x2**2) / 2)
    rms_scal = ((c * x1)**2) / (((c * x1)**2 + (c * x2)**2) / 2)
    assert rms_orig == rms_scal == Fraction(72, 61)
    checks.append(f"rmsnorm_gauge_inv={rms_orig}")

    # 2. Orthogonal residual-stream frame change O = [[3/5, -4/5], [4/5, 3/5]] (O^T O = I)
    a, b = Fraction(3, 5), Fraction(4, 5)
    u = (Fraction(2), Fraction(-3))
    v = (Fraction(5), Fraction(1))
    Ou = (a * u[0] - b * u[1], b * u[0] + a * u[1])
    Ov = (a * v[0] - b * v[1], b * v[0] + a * v[1])
    dot_orig = u[0]*v[0] + u[1]*v[1]
    dot_rot = Ou[0]*Ov[0] + Ou[1]*Ov[1]
    assert dot_orig == dot_rot == 7
    checks.append(f"orth_frame_dot_inv={dot_rot}")

    # 3. SwiGLU / MLP positive neuron scaling (c * w_in, (1/c) * w_out) exact product invariance
    w_in, w_out = Fraction(4, 7), Fraction(-9, 5)
    assert (c * w_in) * (w_out / c) == w_in * w_out
    checks.append(f"neuron_scale_inv={w_in * w_out}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LLAMA_DECODER_GAUGE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
