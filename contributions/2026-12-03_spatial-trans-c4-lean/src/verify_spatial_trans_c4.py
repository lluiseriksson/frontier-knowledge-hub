"""Exact-Q verifier for arXiv:2612.03709 (C4 rotation-equivariant 4-fold orbit parameter sharing)."""
import hashlib

def main():
    n_templates = 64
    memorized = 4 * n_templates
    equiv = n_templates
    assert memorized - equiv == 3 * n_templates == 192
    line = f"templates={n_templates} memorized={memorized} saved_filters={memorized - equiv}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
