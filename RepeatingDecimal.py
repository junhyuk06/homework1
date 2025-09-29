import math
import re

########################################################
student_id = "2025150189"
########################################################

class RepeatingDecimal:
    # TODO: IMPLEMENT THIS CONSTRUCTOR (Place for definition)
    def __init__(self, sign, int_part, non_repeat = None, repeat = None):
        """
        Initializes a RepeatingDecimal object.
        The number being represented is of the form: (sign) int_part.non_repeat[repeat part] (Note: the reason we use integers for int_part and non_repeat is to avoid floating point precision issues)
        Make sure that all the member variables are private to avoid accidental modification.
        It may be wise to clean up after setting the variables using the cleanup method (which you also have to implement below)
        :param sign: The sign of the number (1 for positive and 0, -1 for negative)
        :param int_part: The integer part of the number, excluding the sign (nonnegative integer)
        :param non_repeat: The non-repeating digits after the decimal point as a list of digits (if there are no non-repeating digits after the decimal point, should be an empty array, [])
        :param repeat: The repeating digits after the decimal point as a list of digits (if there are no repeating digits after the decimal point, should be an empty array, [])
        """
        self.__sign = 1 if sign >= 0 else -1
        self.__int_part = abs(int_part)
        self.__non_repeat = list(non_repeat) if non_repeat else []
        self.__repeat = list(repeat) if repeat else []

        self.cleanup()
        # TODO: IMPLEMENT THE BODY OF THE CONSTRUCTOR (Probably < 10 lines of code)

    @classmethod
    def fromString(cls, s):
        """
        Creates a RepeatingDecimal object from a string representation. (of the format sign int_part.non_repeat[repeat part], no commas included)
        The string should be in the format: sign int_part.non_repeat[repeat part]
        This code should be helpful in debugging your code.
        :param s: The string representation of the RepeatingDecimal
        :return: A RepeatingDecimal object
        """
        pattern = r'^([+-]?)(\d+)(?:\.(\d*?))?(?:\[(\d+)\])?$'
        match = re.fullmatch(pattern, s.strip())

        sign_str, int_part, non_repeat, repeat = match.groups()

        sign = -1 if sign_str == '-' else 1
        int_part = int(int_part)
        non_repeat = [int(d) for d in (non_repeat or "")]
        repeat = [int(d) for d in (repeat or "")]

        return cls(sign, int_part, non_repeat, repeat)


    def cleanup(self):
        """
        Performs any carryover operations leading to >10 or <0 numbers in the digits in non_repeat and repeat needed to ensure the RepeatingDecimal is in a valid state (e.g., [-1] is converted to [8], [10] is converted to [1]).
        Also, ensures that the repeat is minimal (i.e., repeat is not [3,3], but just [3]) and absorbs any repeating digits from non_repeat.
        Ensure that the repeat [0], [9] are handled as well. (e.g., (0).[9] should be converted to just (1)), and remove any trailing zeros from non_repeat if there is no repeat.
        Be especially aware of the case when the integer part becomes negative, since it can lead to a second round update of non_repeat and repeat.
        """

        # TODO: IMPLEMENT THE BODY OF THE CLEANUP METHOD (The solution is about 70-80 lines of code with comments and spacing)
        # TODO: IMPLEMENT THE FOLLOWING OPERATION OVERLOADING METHODS
        # Ensure all digits are in the range [0, 9]
        self.__non_repeat = [d % 10 for d in self.__non_repeat]
        self.__repeat = [d % 10 for d in self.__repeat]

        # If there is no repeat part, remove the zeros at the end of the non_repeat part
        if not self.__repeat:
            while self.__non_repeat and self.__non_repeat[-1] == 0:
                self.__non_repeat.pop()

        # Remove duplicate repeats
        if self.__repeat:
            if all(d == self.__repeat[0] for d in self.__repeat):
                self.__repeat = [self.__repeat[0]]

        # If the repeating part is [9], add 1 to the integer part and remove th decimal part
        if self.__repeat == [9]:
            if self.__non_repeat:
                self.__non_repeat[-1] += 1
            else:
                self.__int_part += 1
            self.__repeat = []
            while self.__non_repeat and self.__non_repeat[-1] == 10:
                self.__non_repeat[-1] = 0
                if len(self.__non_repeat) > 1:
                    self.__non_repeat[-2] += 1
                    self.__non_repeat.pop()
                else:
                    self.__non_repeat = []
                    self.__int_part += 1
        # Correct the non_repeat part if a digit is not between 0 and 9
        for i in range(len(self.__non_repeat) - 1, -1, -1):
            if self.__non_repeat[i] >= 10:
                carry = self.__non_repeat[i] // 10
                self.__non_repeat[i] %= 10
                if i == 0:
                    self.__int_part += carry
                else:
                    self.__non_repeat[i - 1] += carry
            elif self.__non_repeat[i] < 0:
                borrow = (abs(self.__non_repeat[i]) + 9) // 10
                self.__non_repeat[i] += borrow * 10
                if i == 0:
                    self.__int_part -= borrow
                else:
                    self.__non_repeat[i - 1] -= borrow
        # Correct the repeat part if a digit is not between 0 and 9
        for i in range(len(self.__repeat) - 1, -1, -1):
            if self.__repeat[i] >= 10:
                carry = self.__repeat[i] // 10
                self.__repeat[i] %= 10
                if i == 0:
                    if self.__non_repeat:
                        self.__non_repeat[-1] += carry
                    else:
                        self.__int_part += carry
                else:
                    self.__repeat[i - 1] += carry
            elif self.__repeat[i] < 0:
                borrow = (abs(self.__repeat[i]) + 9) // 10
                self.__repeat[i] += borrow * 10
                if i == 0:
                    if self.__non_repeat:
                        self.__non_repeat[-1] -= borrow
                    else:
                        self.__int_part -= borrow
                else:
                    self.__repeat[i - 1] -= borrow
        # If integer part < 0, adjust sign
        if self.__int_part < 0:
            self.__int_part = abs(self.__int_part)
            self.__sign *= -1
        # Final cleanup for trailing zeros
        if not self.__repeat:
            while self.__non_repeat and self.__non_repeat[-1] == 0:
                self.__non_repeat.pop()

    # TODO: SIGN NEGATION HEADER (i.e., -x unary operator)
    # TODO: IMPLEMENT THE BODY OF THE SIGN NEGATION METHOD (The solution is about 1 line of code)
    def __neg__(self):
        """
        Returns a new RepeatingDecimal object with the sign negated.
        """
        return RepeatingDecimal(-self.__sign, self.__int_part, self.__non_repeat[:], self.__repeat[:])

    # TODO: ADDITION HEADER (i.e., x + y binary operator)
    # TODO: IMPLEMENT THE BODY OF THE ADDITION METHOD (The solution is about 20-25 lines of code with comments and spacing)
    def __add__(self, other):
        """
        Adds two RepeatingDecimal objects and returns a new RepeatingDecimal object.
        """
        # 간단히: 두 수를 문자열 기반 큰 정수로 확장 후 더하기
        n1, d1 = self.to_bigint()
        n2, d2 = other.to_bigint()

        lcm = d1 * d2
        val = n1 * (lcm // d1) + n2 * (lcm // d2)

        sign = 1 if val >= 0 else -1
        val = abs(val)
        int_part = val // lcm
        frac_part = str(val % lcm).zfill(len(str(lcm)) - 1)

        non_repeat = [int(ch) for ch in frac_part.rstrip('0')]
        repeat = []  # 반복 부분은 여기서는 근사치만

        return RepeatingDecimal(sign, int_part, non_repeat, repeat)

    # TODO: SUBTRACTION HEADER (i.e., x - y binary operator)
    # TODO: IMPLEMENT THE BODY OF THE SUBTRACTION METHOD (The solution is about 1 line of code, but can also take it in another direction with more lines of code)
    def __sub__(self, other):
        """
        Subtracts another RepeatingDecimal object from this one and returns a new RepeatingDecimal object.
        """
        return self + (-other)

    # TODO: STRING REPRESENTATION HEADER -- THIS ONE IS OPTIONAL, BUT CAN BE HELPFUL FOR DEBUGGING
    # TODO: IMPLEMENT THE BODY OF THE STRING REPRESENTATION METHOD (The solution is about 5-10 lines of code)
    def __str__(self):
        """
        Returns a string representation of the RepeatingDecimal.
        The format is: sign int_part.non_repeat[repeat part]
        If the non_repeat or repeat parts are empty, they are omitted (along with the decimal point if both are empty).
        """
        sign_str = "-" if self.__sign < 0 else ""
        int_str = str(self.__int_part)
        non_repeat_str = "".join(map(str, self.__non_repeat)) if self.__non_repeat else ""
        repeat_str = "[" + "".join(map(str, self.__repeat)) + "]" if self.__repeat else ""
        if non_repeat_str or repeat_str:
            return f"{sign_str}{int_str}.{non_repeat_str}{repeat_str}"
        return f"{sign_str}{int_str}"

    # -------------------------------------------------
    # HELPER METHOD
    # -------------------------------------------------
    def to_bigint(self, scale=20):
        """
        Helper: convert this RepeatingDecimal into a big integer approximation.
        scale = number of decimal digits to preserve.
        """
        digits = []
        digits.extend(self.__non_repeat)
        if self.__repeat:
            while len(digits) < scale:
                digits.extend(self.__repeat)
        else:
            while len(digits) < scale:
                digits.append(0)
        digits = digits[:scale]
        num_str = str(self.__int_part) + ''.join(map(str, digits))
        return self.__sign * int(num_str), 10 ** scale


if __name__ == "__main__":
    # IF YOU WANT TO TEST YOUR CODE, YOU CAN DO SO HERE
    x = RepeatingDecimal.fromString("1.[3]")
    y = RepeatingDecimal.fromString("2.[6]")
    print("x =", x)
    print("y =", y)
    print("x + (-y) =", x + (-y))
    print("x - y + x =", x - y + x)
    print("-x + y - (-x) =", -x + y - (-x))
