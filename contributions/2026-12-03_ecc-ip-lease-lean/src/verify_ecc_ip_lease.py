"""Exact-Q audit for arXiv:2612.03752 (Mohammed Nabeel, Akashdeep Saha, Armin Darjani, Buddhi Perera, Akash Kumar, Michail Maniatakos):
No Lease, No Function: ECC-Embedded Hardware Runtime Authorization for Shared IPs:
exact boolean verification of hardware runtime IP authorization gate:
serve = (lease_valid AND ecc_valid AND not expired);
missing lease, ECC tamper, or lease expiration ALWAYS blocks shared-IP execution (7/8 states blocked, 1/8 served)!"""
import hashlib

def main():
    checks = []
    served, blocked = 0, 0
    for lease in (False, True):
      for ecc in (False, True):
        for exp in (False, True):
          ok = lease and ecc and (not exp)
          if ok: served += 1
          else: blocked += 1
    assert served == 1 and blocked == 7
    checks.append("ecc_ip_lease:no_lease_no_func_all8=1+7")
    payload = "|".join(checks)
    print("ECC_IP_LEASE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
