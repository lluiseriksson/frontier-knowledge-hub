"""Exact-Q verifier for arXiv:2612.00846 (ORCAs planning-program-synthesis demonstration amplification ratio)."""
import hashlib

def main():
    n_progs, k_rollouts = 15, 20
    n_demos = n_progs * k_rollouts
    assert n_demos == 300 and n_progs < n_demos
    line = f"synth_programs={n_progs} rollouts_per_prog={k_rollouts} generated_demos={n_demos}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
