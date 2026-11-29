from collections import Counter

class Solution:
    def basicCalculatorIV(self, expression, evalvars, evalints):
        values = dict(zip(evalvars, evalints))

        def tokenize(expr):
            tokens = []
            i = 0

            while i < len(expr):
                if expr[i].isspace():
                    i += 1
                elif expr[i].isalpha():
                    j = i
                    while j < len(expr) and expr[j].isalpha():
                        j += 1
                    tokens.append(expr[i:j])
                    i = j
                elif expr[i].isdigit():
                    j = i
                    while j < len(expr) and expr[j].isdigit():
                        j += 1
                    tokens.append(int(expr[i:j]))
                    i = j
                else:
                    tokens.append(expr[i])
                    i += 1

            return tokens

        def add(a, b):
            result = Counter(a)
            result.update(b)
            return +result if False else Counter({k: v for k, v in result.items() if v})

        def multiply(a, b):
            result = Counter()

            for x, cx in a.items():
                for y, cy in b.items():
                    key = tuple(sorted(x + y))
                    result[key] += cx * cy

            return Counter({k: v for k, v in result.items() if v})

        tokens = tokenize(expression)
        index = 0

        def parse():
            nonlocal index

            def factor():
                nonlocal index

                if tokens[index] == '(':
                    index += 1
                    result = parse()
                    index += 1
                    return result

                token = tokens[index]
                index += 1

                if isinstance(token, int):
                    return {(): token}

                if token in values:
                    return {(): values[token]}

                return {(token,): 1}

            def term():
                nonlocal index
                result = factor()

                while index < len(tokens) and tokens[index] == '*':
                    index += 1
                    result = multiply(result, factor())

                return result

            result = term()

            while index < len(tokens) and tokens[index] in ('+', '-'):
                op = tokens[index]
                index += 1
                right = term()

                for key, value in right.items():
                    result[key] = result.get(key, 0) + (value if op == '+' else -value)

                result = {k: v for k, v in result.items() if v}

            return result

        polynomial = parse()

        terms = sorted(
            polynomial.items(),
            key=lambda item: (-len(item[0]), item[0])
        )

        return [
            (str(coef) if not variables else str(coef) + '*' + '*'.join(variables))
            for variables, coef in terms
            if coef
        ]