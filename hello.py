#!/usr/bin/env python3
"""Simple factorial program.

Usage:
  python hello.py 5
  python hello.py    # then input when prompted
"""
import sys

def factorial_iter(n: int) -> int:
	"""Iterative factorial. Raises ValueError for negative n."""
	if n < 0:
		raise ValueError("n must be non-negative")
	result = 1
	for i in range(2, n + 1):
		result *= i
	return result

def factorial_rec(n: int) -> int:
	"""Recursive factorial. Raises ValueError for negative n."""
	if n < 0:
		raise ValueError("n must be non-negative")
	return 1 if n == 0 else n * factorial_rec(n - 1)

def main() -> None:
	if len(sys.argv) > 1:
		arg = sys.argv[1]
	else:
		arg = input("Enter a non-negative integer: ").strip()
	try:
		n = int(arg)
		if n < 0:
			raise ValueError()
	except ValueError:
		print("Error: please provide a non-negative integer.")
		sys.exit(1)

	it = factorial_iter(n)
	rec = factorial_rec(n)
	print(f"factorial({n}) = {it}")
	if it != rec:
		print("Warning: iterative and recursive results differ!")
	# show small sequence for convenience
	if n <= 10:
		seq = [factorial_iter(i) for i in range(n + 1)]
		print("sequence 0..n:", seq)

if __name__ == "__main__":
	main()