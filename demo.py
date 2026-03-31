from semiring import BSemiring


def main():
    semiring = BSemiring(n=9, i=5)
    print(semiring, end="\n\n")
    semiring.cayley_add()
    print()
    semiring.cayley_mult()


if __name__ == "__main__":
    main()