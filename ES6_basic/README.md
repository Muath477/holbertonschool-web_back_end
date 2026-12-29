# ES6 Basics

The basics of ES6 (ECMAScript 2015): `const` and `let`, block scope, arrow functions, default and rest parameters,
the spread operator, template literals, object shorthand, computed property names, method properties and `for...of`.

## Files

| File | Description |
| --- | --- |
| `0-constants.js` | `taskFirst` uses `const`, `taskNext` uses `let`. |
| `1-block-scoped.js` | `taskBlock(trueOrFalse)`: the variables inside the `if` block do not overwrite the outer ones. |
| `2-arrow.js` | `getNeighborhoodsList`: `addNeighborhood` is an arrow function. |
| `3-default-parameter.js` | `getSumOfHoods(initialNumber, expansion1989 = 89, expansion2019 = 19)`. |
| `4-rest-parameter.js` | `returnHowManyArguments(...args)`: the number of arguments passed. |
| `5-spread-operator.js` | `concatArrays(array1, array2, string)`: both arrays and the letters of the string. |
| `6-string-interpolation.js` | `getSanFranciscoDescription`: the description built with a template literal. |
| `7-getBudgetObject.js` | `getBudgetObject(income, gdp, capita)` with property shorthand. |
| `8-getBudgetCurrentYear.js` | `getBudgetForCurrentYear(income, gdp, capita)` with computed property names. |
| `9-getFullBudget.js` | `getFullBudgetObject(income, gdp, capita)` with method properties. |
| `10-loops.js` | `appendToEachArrayValue(array, appendString)` with `for...of`. |
| `11-createEmployeesObject.js` | `createEmployeesObject(departmentName, employees)`: `{ departmentName: employees }`. |
| `12-createReportObject.js` | `createReportObject(employeesList)`: `allEmployees` and `getNumberOfDepartments`. |

## Setup

- Ubuntu 20.04, Node 20.x.x, npm 9.x.x
- `npm install` installs Jest, Babel and ESLint from `package.json`
- `npm run dev 0-main.js` runs a main file, `npx eslint [0-9]*.js` checks the style
