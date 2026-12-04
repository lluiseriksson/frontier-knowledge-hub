"""Exact-Q verifier for arXiv:2612.03224 (CrossExam 5,713 quadruples x 4 image-response pairs = 22,852)."""
import hashlib

def main():
    quads = 5713
    evals_per_quad = 2 * 2
    total_judgments = quads * evals_per_quad
    assert total_judgments == 22852
    line = f"quads={quads} evals_per_quad={evals_per_quad} total_judgments={total_judgments}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
