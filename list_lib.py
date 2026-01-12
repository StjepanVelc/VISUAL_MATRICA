from typing import List, Any, Iterable, Tuple, Union

# =========================
#  LIST FUNKCIJE
# =========================

def slice(the_list: List[Any], start: int, end: int) -> List[Any]:
    """
    Vraća novi list s elementima od indeksa start (uključivo)
    do end (isključivo), slično kao the_list[start:end].

    Time:  O(n)  gdje je n = end - start
    Space: O(n)
    """
    if not isinstance(start, int) or not isinstance(end, int):
        raise TypeError("start i end moraju biti cijeli brojevi.")

    if start < 0 or end < 0:
        raise ValueError("Negativni indeksi nisu podržani u ovoj custom verziji.")

    if start > end:
        raise ValueError("start ne smije biti veći od end.")

    if end > len(the_list):
        raise IndexError("end indeks je izvan granica liste.")

    result = []
    for i in range(start, end):
        result.append(the_list[i])
    return result


def splice(the_list: List[Any], start: int, delete_count: int, *items: Any) -> List[Any]:
    """
    Imitira JS Array.splice:
    - briše delete_count elemenata počevši od start
    - na to mjesto ubacuje items
    - vraća listu obrisanih elemenata

    Time:  O(n), jer koristi slice i slice-assign
    Space: O(k) za obrisane elemente
    """
    if not isinstance(start, int) or not isinstance(delete_count, int):
        raise TypeError("start i delete_count moraju biti cijeli brojevi.")

    if delete_count < 0:
        raise ValueError("delete_count ne može biti negativan.")

    # Normalizacija start indeksa (ako je > len, pomakni na kraj)
    if start < 0:
        raise ValueError("Za ovu verziju ne podržavamo negativan start indeks.")
    if start > len(the_list):
        start = len(the_list)

    # Ograniči delete_count da ne ide preko kraja liste
    delete_end = min(start + delete_count, len(the_list))

    # Sačuvaj obrisane elemente
    removed = the_list[start:delete_end]

    # Zamijeni taj segment novim elementima
    the_list[start:delete_end] = list(items)

    return removed


def newList(*elements: Any) -> List[Any]:
    """
    Stvara novi list od danih elemenata.
    Time:  O(n)
    """
    return list(elements)


def indexOf(the_list: List[Any], element: Any) -> int:
    """
    Vraća indeks prvog pojavljivanja elementa u listi ili -1 ako ga nema.

    Time:  O(n)
    """
    for index, item in enumerate(the_list):
        if item == element:
            return index
    return -1


def binary_search(the_list: List[Any], target: Any) -> int:
    """
    Klasična binarna pretraga po SORTIRANOJ listi.
    Vraća indeks target-a ili -1 ako ga nema.

    Time:  O(log n)
    """
    left, right = 0, len(the_list) - 1

    while left <= right:
        mid = (left + right) // 2
        value = the_list[mid]

        if value == target:
            return mid
        elif value < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def push(the_list: List[Any], *elements: Any) -> int:
    """
    Dodaje elemente na kraj liste (kao JS push) i vraća novu dužinu liste.

    Time:  amortizirano O(k), gdje je k broj dodanih elemenata
    """
    for element in elements:
        the_list.append(element)
    return len(the_list)


# =========================
#  MATRIX KLASA
# =========================

Number = Union[int, float]


class Matrix:
    """
    Jednostavna 2D matrica:

    - podržava zbrajanje, oduzimanje, množenje matrica
    - transpose()
    - shape()
    - == za usporedbu

    Interno čuva podatke kao list[list[Number]].
    """

    def __init__(self, data: Iterable[Iterable[Number]]):
        # Pretvori u listu listi i provjeri da nije prazno
        rows = [list(row) for row in data]

        if not rows:
            raise ValueError("Matrica ne može biti prazna.")

        row_lengths = {len(r) for r in rows}
        if len(row_lengths) != 1:
            raise ValueError("Sve vrste matrice moraju imati isti broj stupaca.")

        self.data: List[List[Number]] = rows
        self.rows: int = len(rows)
        self.cols: int = len(rows[0])

    def shape(self) -> Tuple[int, int]:
        """Vraća (broj_redova, broj_stupaca)."""
        return self.rows, self.cols

    # ------- Pomoćne provjere -------

    def _check_same_shape(self, other: "Matrix"):
        if self.shape() != other.shape():
            raise ValueError(
                f"Matrice moraju biti istih dimenzija. "
                f"Lijeva: {self.shape()}, desna: {other.shape()}"
            )

    def _check_multiplication_compatible(self, other: "Matrix"):
        if self.cols != other.rows:
            raise ValueError(
                f"Matrice nisu kompatibilne za množenje. "
                f"(self.cols={self.cols}, other.rows={other.rows})"
            )

    # ------- Operatori -------

    def __add__(self, other: "Matrix") -> "Matrix":
        """Zbrajanje matrica iste dimenzije."""
        if not isinstance(other, Matrix):
            return NotImplemented

        self._check_same_shape(other)

        result = [
            [self.data[i][j] + other.data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ]
        return Matrix(result)

    def __sub__(self, other: "Matrix") -> "Matrix":
        """Oduzimanje matrica iste dimenzije."""
        if not isinstance(other, Matrix):
            return NotImplemented

        self._check_same_shape(other)

        result = [
            [self.data[i][j] - other.data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ]
        return Matrix(result)

    def __mul__(self, other: Union["Matrix", Number]) -> "Matrix":
        """
        Množenje:

        - Ako je other broj -> skalarno množenje.
        - Ako je Matrix -> matrično množenje (klasična definicija).
        """
        # Skalarno množenje
        if isinstance(other, (int, float)):
            result = [
                [self.data[i][j] * other for j in range(self.cols)]
                for i in range(self.rows)
            ]
            return Matrix(result)

        # Matrica * matrica
        if isinstance(other, Matrix):
            self._check_multiplication_compatible(other)

            result = [
                [
                    sum(self.data[i][k] * other.data[k][j] for k in range(self.cols))
                    for j in range(other.cols)
                ]
                for i in range(self.rows)
            ]
            return Matrix(result)

        return NotImplemented

    def __rmul__(self, other: Number) -> "Matrix":
        """Omogućava 2 * M (skalar lijevo)."""
        return self.__mul__(other)

    def transpose(self) -> "Matrix":
        """
        Vraća transponiranu matricu.

        Time:  O(rows * cols)
        """
        result = [
            [self.data[j][i] for j in range(self.rows)]
            for i in range(self.cols)
        ]
        return Matrix(result)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Matrix):
            return False
        return self.data == other.data

    def __repr__(self) -> str:
        """
        Lijep ispis u konzoli, npr:

        Matrix([
          [1, 2],
          [3, 4]
        ])
        """
        inner = ",\n  ".join(str(row) for row in self.data)
        return f"Matrix([\n  {inner}\n])"
# ---------------------------------------------------------
# TESTIRANJE KLASE MATRIX   
# ---------------------------------------------------------

if __name__ == "__main__":
    A = Matrix([[1, 2, 3], [4, 5, 6]])
    B = Matrix([[7, 8, 9], [10, 11, 12]])
    C = Matrix([[1, 2], [3, 4], [5, 6]])

    print("Matrica A:")
    print(A)
    print("Matrica B:")
    print(B)
    print("Matrica C:")
    print(C)

    print("\nA + B:")
    print(A + B)

    print("\nB - A:")
    print(B - A)

    print("\nA * 2:")
    print(A * 2)

    print("\nA * C:")
    print(A * C)

    print("\nTransponirana A:")
    print(A.transpose())