"""Exact-Q verifier for arXiv:2612.01853 (Monocular-inertial SLAM depth-lift scale-bias propagation)."""
import hashlib

def main():
    s_true, s_est, z_px = 5, 7, 12
    assert s_est * z_px - s_true * z_px == (s_est - s_true) * z_px == 24
    line = f"true_depth={s_true * z_px} est_depth={s_est * z_px} metric_bias={(s_est - s_true) * z_px}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
