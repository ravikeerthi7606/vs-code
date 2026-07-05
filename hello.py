"""Simple example script that prints a greeting.

This module demonstrates a minimal script entry point with a
`main()` function and a module-level docstring. It's intended for
manual runs and examples.
"""


def main() -> None:
	"""Print a hello message to standard output.

	This function exists so the module can be imported without
	immediately producing output, and provides a clear entry point
	for running the script.
	"""

	print("hello world")


if __name__ == '__main__':
	main()