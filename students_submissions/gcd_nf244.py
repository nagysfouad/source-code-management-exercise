# gcd_nf244.py

def gcd(a: int, b: int) -> int:

    # Validate inputs
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: Both inputs are not integers.")
        return None

    # Edge case: both numbers are zero
    if a == 0 and b == 0:
        print("Error: GCD is undefined for both numbers being zero.")
        return None

    # Ensure non-negative inputs for computation
    a, b = abs(a), abs(b)

    # Base case
    if b == 0:
        return a

    # Recursive case
    return gcd(b, a % b)


# Test cases
if __name__ == "__main__":
    print(gcd(54, 24))    # Expected output: 6
    print(gcd(48, 18))    # Expected output: 6
    print(gcd(101, 10))   # Expected output: 1
    print(gcd(-42, 56))   # Expected output: 14
    print(gcd(0, 7))      # Expected output: 7
    print(gcd(0, 0))      # Expected error + None
    print(gcd("a", 5))    # Expected error + None
