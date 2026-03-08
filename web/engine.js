function isNearlyZero(value) {
  return Math.abs(value) < 1e-12;
}

function isInteger(value) {
  return Number.isInteger(value);
}

function formatReal(value) {
  if (!Number.isFinite(value)) {
    throw new Error("Result is not finite.");
  }

  if (isInteger(value)) {
    return String(value);
  }

  const absolute = Math.abs(value);
  if ((absolute >= 1e9 || (absolute > 0 && absolute < 1e-6))) {
    return value.toExponential(12).replace("e+", "E+").replace("e-", "E-");
  }

  return Number(value.toPrecision(15)).toString();
}

function makeComplex(real, imaginary) {
  return { kind: "complex", real, imaginary };
}

function isComplex(value) {
  return typeof value === "object" && value?.kind === "complex";
}

function simplifyComplex(value) {
  const real = isNearlyZero(value.real) ? 0 : value.real;
  const imaginary = isNearlyZero(value.imaginary) ? 0 : value.imaginary;
  if (imaginary === 0) {
    return real;
  }
  return makeComplex(real, imaginary);
}

function formatComplex(value) {
  const sign = value.imaginary >= 0 ? "+" : "-";
  return `${formatReal(value.real)}${sign}${formatReal(Math.abs(value.imaginary))}j`;
}

function formatNumber(value) {
  return isComplex(value) ? formatComplex(value) : formatReal(value);
}

function parseComplex(raw) {
  const normalized = raw.trim().replace(/\s+/g, "").replace(/i/g, "j");
  if (!normalized.includes("j")) {
    const numeric = Number(normalized);
    if (Number.isNaN(numeric)) {
      throw new Error("Invalid number.");
    }
    return numeric;
  }

  if (normalized === "j" || normalized === "+j") {
    return makeComplex(0, 1);
  }
  if (normalized === "-j") {
    return makeComplex(0, -1);
  }

  const withoutJ = normalized.slice(0, -1);
  let splitIndex = -1;
  for (let index = 1; index < withoutJ.length; index += 1) {
    const character = withoutJ[index];
    const previous = withoutJ[index - 1];
    if ((character === "+" || character === "-") && previous !== "e" && previous !== "E") {
      splitIndex = index;
    }
  }

  if (splitIndex === -1) {
    const imaginary = Number(withoutJ);
    if (Number.isNaN(imaginary)) {
      throw new Error("Invalid complex number.");
    }
    return makeComplex(0, imaginary);
  }

  const real = Number(withoutJ.slice(0, splitIndex));
  const imaginary = Number(withoutJ.slice(splitIndex));
  if (Number.isNaN(real) || Number.isNaN(imaginary)) {
    throw new Error("Invalid complex number.");
  }
  return makeComplex(real, imaginary);
}

function toComplex(value) {
  return isComplex(value) ? value : makeComplex(value, 0);
}

function addNumbers(first, second) {
  if (isComplex(first) || isComplex(second)) {
    const left = toComplex(first);
    const right = toComplex(second);
    return simplifyComplex(makeComplex(left.real + right.real, left.imaginary + right.imaginary));
  }
  return first + second;
}

function subtractNumbers(first, second) {
  if (isComplex(first) || isComplex(second)) {
    const left = toComplex(first);
    const right = toComplex(second);
    return simplifyComplex(makeComplex(left.real - right.real, left.imaginary - right.imaginary));
  }
  return first - second;
}

function multiplyNumbers(first, second) {
  if (isComplex(first) || isComplex(second)) {
    const left = toComplex(first);
    const right = toComplex(second);
    return simplifyComplex(
      makeComplex(
        left.real * right.real - left.imaginary * right.imaginary,
        left.real * right.imaginary + left.imaginary * right.real
      )
    );
  }
  return first * second;
}

function divideNumbers(first, second) {
  if ((isComplex(second) && isNearlyZero(second.real) && isNearlyZero(second.imaginary)) || second === 0) {
    throw new Error("Division by zero is not allowed.");
  }

  if (isComplex(first) || isComplex(second)) {
    const left = toComplex(first);
    const right = toComplex(second);
    const denominator = right.real ** 2 + right.imaginary ** 2;
    return simplifyComplex(
      makeComplex(
        (left.real * right.real + left.imaginary * right.imaginary) / denominator,
        (left.imaginary * right.real - left.real * right.imaginary) / denominator
      )
    );
  }

  return first / second;
}

function powerNumbers(first, second) {
  if (isComplex(first) || isComplex(second)) {
    throw new Error("Complex powers are not supported offline.");
  }
  return first ** second;
}

function calculateBasic(firstRaw, secondRaw, operation) {
  const first = parseComplex(firstRaw);
  const second = parseComplex(secondRaw);
  let result;

  if (operation === "+") {
    result = addNumbers(first, second);
  } else if (operation === "-") {
    result = subtractNumbers(first, second);
  } else if (operation === "*") {
    result = multiplyNumbers(first, second);
  } else if (operation === "/") {
    result = divideNumbers(first, second);
  } else if (operation === "^") {
    result = powerNumbers(first, second);
  } else {
    throw new Error("Invalid operation.");
  }

  return { result: `${formatNumber(first)} ${operation} ${formatNumber(second)} = ${formatNumber(result)}` };
}

function normalizeMathExpression(expression) {
  return expression
    .trim()
    .replace(/\^/g, "**")
    .replace(/\bln\(/g, "Math.log(")
    .replace(/\blog\(/g, "Math.log10(")
    .replace(/\bsqrt\(/g, "Math.sqrt(")
    .replace(/\bsin\(/g, "Math.sin(")
    .replace(/\bcos\(/g, "Math.cos(")
    .replace(/\btan\(/g, "Math.tan(")
    .replace(/\bexp\(/g, "Math.exp(")
    .replace(/\bpi\b/gi, "Math.PI")
    .replace(/\be\b/g, "Math.E");
}

function validateExpression(expression, allowVariableX = false) {
  const pattern = allowVariableX
    ? /^[0-9+\-*/^().,\sA-Za-z_]*$/
    : /^[0-9+\-*/^().,\sA-Za-z_]*$/;
  if (!pattern.test(expression)) {
    throw new Error("Invalid expression.");
  }
}

function evaluateNumericExpression(expression, xValue = null) {
  validateExpression(expression, xValue !== null);
  let normalized = normalizeMathExpression(expression);
  if (xValue !== null) {
    normalized = normalized.replace(/\bx\b/g, `(${xValue})`);
  }
  const evaluator = Function(`"use strict"; return (${normalized});`);
  const result = evaluator();
  if (typeof result !== "number" || Number.isNaN(result) || !Number.isFinite(result)) {
    throw new Error("Expression did not produce a finite number.");
  }
  return result;
}

function simplifyExpressionExactly(expression) {
  const normalized = expression.trim().replace(/\s+/g, "");
  if (/^sqrt\((\d+)\)$/i.test(normalized)) {
    const number = Number(normalized.match(/^sqrt\((\d+)\)$/i)[1]);
    const root = Math.sqrt(number);
    return Number.isInteger(root) ? String(root) : `sqrt(${number})`;
  }
  if (/^ln\(e\)$/i.test(normalized) || /^log\(10\)$/i.test(normalized) || /^sin\(pi\/2\)$/i.test(normalized)) {
    return "1";
  }
  if (/^cos\(0\)$/i.test(normalized) || /^exp\(0\)$/i.test(normalized)) {
    return "1";
  }
  if (/^tan\(0\)$/i.test(normalized)) {
    return "0";
  }
  return normalized;
}

function evaluateExpression(expression) {
  const exact = simplifyExpressionExactly(expression);
  const approximate = formatReal(evaluateNumericExpression(expression));
  return {
    result: `${expression.trim()} = ${exact}`,
    details: approximate,
  };
}

function integrateExpression(expression, start, end) {
  const a = Number(start);
  const b = Number(end);
  if (!Number.isFinite(a) || !Number.isFinite(b)) {
    throw new Error("Start and end must be valid numbers.");
  }

  const segments = 400;
  const step = (b - a) / segments;
  let total = 0;

  for (let index = 0; index <= segments; index += 1) {
    const x = a + index * step;
    const value = evaluateNumericExpression(expression, x);
    const coefficient = index === 0 || index === segments ? 1 : index % 2 === 0 ? 2 : 4;
    total += coefficient * value;
  }

  const result = (step / 3) * total;
  return {
    result: `Integral of ${expression} on [${a}, ${b}] = ${formatReal(result)}`,
    details: "Computed with Simpson's rule.",
  };
}

function rootExpression(expression, start, end) {
  let a = Number(start);
  let b = Number(end);
  if (!Number.isFinite(a) || !Number.isFinite(b)) {
    throw new Error("Start and end must be valid numbers.");
  }

  let fa = evaluateNumericExpression(expression, a);
  let fb = evaluateNumericExpression(expression, b);
  if (fa === 0) {
    return { result: `Root of ${expression} on [${a}, ${b}] = ${formatReal(a)}`, details: "Iterations: 0" };
  }
  if (fb === 0) {
    return { result: `Root of ${expression} on [${a}, ${b}] = ${formatReal(b)}`, details: "Iterations: 0" };
  }
  if (fa * fb > 0) {
    throw new Error("Root mode requires the function to change sign on the interval.");
  }

  let iterations = 0;
  while (iterations < 100) {
    const midpoint = (a + b) / 2;
    const fm = evaluateNumericExpression(expression, midpoint);
    if (Math.abs(fm) < 1e-10 || Math.abs(b - a) < 1e-10) {
      return {
        result: `Root of ${expression} on [${Number(start)}, ${Number(end)}] = ${formatReal(midpoint)}`,
        details: `Iterations: ${iterations + 1}`,
      };
    }
    if (fa * fm < 0) {
      b = midpoint;
      fb = fm;
    } else {
      a = midpoint;
      fa = fm;
    }
    iterations += 1;
  }

  const midpoint = (a + b) / 2;
  return {
    result: `Root of ${expression} on [${Number(start)}, ${Number(end)}] = ${formatReal(midpoint)}`,
    details: `Iterations: ${iterations}`,
  };
}

function evaluateScientific(task, expression, start, end) {
  if (task === "Integrate") {
    return integrateExpression(expression, start, end);
  }
  if (task === "Root") {
    return rootExpression(expression, start, end);
  }
  throw new Error("Invalid scientific task.");
}

export { calculateBasic, evaluateExpression, evaluateScientific };
