import numpy as np
from semiring import BSemiring


class SemiringMatrix:
    def __init__(self, semiring: BSemiring, data):
        self.semiring = semiring
        self.data = np.array(data, dtype=int)

        if self.data.ndim != 2:
            raise ValueError("Matrix must be 2D")

    def shape(self):
        return self.data.shape

    def __repr__(self):
        return f"{self.data}"

    def __add__(self, other):
        if self.shape() != other.shape():
            raise ValueError("Shape mismatch")

        result = np.zeros_like(self.data)

        for i in range(self.data.shape[0]):
            for j in range(self.data.shape[1]):
                result[i, j] = self.semiring.add(
                    self.data[i, j],
                    other.data[i, j]
                )

        return SemiringMatrix(self.semiring, result)

    def __matmul__(self, other):
        rows_a, cols_a = self.data.shape
        rows_b, cols_b = other.data.shape

        if cols_a != rows_b:
            raise ValueError("Invalid matrix dimensions")

        result = np.zeros((rows_a, cols_b), dtype=int)

        for i in range(rows_a):
            for j in range(cols_b):
                val = self.semiring.zero()

                for k in range(cols_a):
                    prod = self.semiring.mult(
                        self.data[i, k],
                        other.data[k, j]
                    )
                    val = self.semiring.add(val, prod)

                result[i, j] = val

        return SemiringMatrix(self.semiring, result)

    def __pow__(self, power):
        rows, cols = self.data.shape

        if rows != cols:
            raise ValueError("Matrix powers require a square matrix")

        if power < 0:
            raise ValueError("Negative powers are not supported")

        if power == 0:
            return identity_matrix(self.semiring, rows)

        result = self
        for _ in range(power - 1):
            result = result @ self

        return result

    def scalar_mult(self, scalar):
        result = np.zeros_like(self.data)

        for i in range(self.data.shape[0]):
            for j in range(self.data.shape[1]):
                result[i, j] = self.semiring.mult(scalar, self.data[i, j])

        return SemiringMatrix(self.semiring, result)

    def eval_polynomial(self, coeffs):
        """
        coeffs = [c0, c1, c2, ...]
        represents:
            c0*I + c1*M + c2*M^2 + ...
        using semiring operations.
        """
        rows, cols = self.data.shape

        if rows != cols:
            raise ValueError("Polynomial evaluation requires a square matrix")

        result = zero_matrix(self.semiring, rows, cols)

        for power, coeff in enumerate(coeffs):
            if power == 0:
                term = identity_matrix(self.semiring, rows).scalar_mult(coeff)
            else:
                term = (self ** power).scalar_mult(coeff)

            result = result + term

        return result


def identity_matrix(semiring, size):
    data = np.zeros((size, size), dtype=int)

    for i in range(size):
        data[i, i] = semiring.one()

    return SemiringMatrix(semiring, data)


def zero_matrix(semiring, rows, cols):
    return SemiringMatrix(semiring, np.zeros((rows, cols), dtype=int))