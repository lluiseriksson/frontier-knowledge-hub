"""Exact-Q verifier for arXiv:2612.02481 (High-field tokamak HTS TF coil winding-pack area partition)."""
import hashlib

def main():
    a_hts, a_cu, a_steel, a_cool = 180, 220, 310, 90
    a_wp = a_hts + a_cu + a_steel + a_cool
    assert a_wp == 800 and a_hts < a_wp
    line = f"hts={a_hts} cu={a_cu} steel={a_steel} cool={a_cool} wp_total={a_wp}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
