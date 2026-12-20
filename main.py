"""Even-square sum: read space-separated integers from stdin and print the
sum of the squares of the even ones as a single decimal number.

Parity is decided from each token's last digit byte, so odd tokens are
skipped without ever being converted; even tokens go through Python's
exact big integers, so arbitrarily large values square and sum without
any rounding. Empty input prints 0.
"""
import sys


def main() -> None:
    data = sys.stdin.buffer.read()
    total = 0
    for token in data.split():
        # Last byte is the final decimal digit; even digits are 0,2,4,6,8.
        if token[-1] in b"02468":
            value = int(token)
            total += value * value
    sys.stdout.write(str(total) + "\n")


if __name__ == "__main__":
    main()
