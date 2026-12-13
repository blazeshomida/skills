# Analytical and financial examples

These are visualization checks, not definitions of a trading strategy or a statistical methodology. Use the project's authoritative metric contracts and data pipeline. Validate with the actual analyst or data owner when definitions are uncertain.

## Time series and trading reports

- Distinguish account balance, equity, realized/unrealized P&L, cumulative net P&L and drawdown. Label currency, percentage or R-multiple units and reference values; avoid comparing incompatible measures on one scale.
- Specify time zone, session, sampling frequency, missing observations and trading gaps. Do not interpolate across gaps or treat missing values as zero without an explicit justified contract. For OHLC displays, verify each bar's interval, open/high/low/close and aggregation.
- Define drawdown sign and reference peak, and whether the measure is in cash or percentage. Keep equity and drawdown visually distinct; match tooltip values to the authoritative series.
- Distinguish gross versus net returns, fees, simulated versus realized trades and backtest versus out-of-sample results. Do not imply live performance or causal findings from historical/synthetic results.
- For distribution plots, label sample size, bins or quantile conventions and meaningful units. For groups with unequal counts, state denominators and distinguish probability density, proportion and count.

## Prop evaluation simulation

Define the event (pass, fail or other resolution), cohort, time origin, simulation horizon, program expiration and handling of unresolved runs. Horizon is an analysis cutoff, expiration is a program rule; they need not coincide. Do not treat every run unresolved at the horizon as a failure unless the model explicitly defines that outcome. Label estimated pass probability by the stated time and denominator, and distinguish conditional success among resolved runs from unconditional success among all starts.

For time-to-resolution graphics, account for unresolved/censored observations and competing pass/fail outcomes using an appropriate domain method. Do not substitute a histogram of resolved runs for an unconditional probability of passing. Show the horizon, observed resolution, unresolved fraction and simulation assumptions; use uncertainty only when supported by a valid estimation method. Distinguish statistical sampling error from uncertainty in the strategy assumptions.

## Validation

Use small independently calculated fixtures for metric values, signs, units, aggregation and filters. Check underlying chart data and rendered marks; verify accessible summaries and alternative table values. A plausible chart does not validate the simulation, source data or backtest. Report scope, assumptions, and gaps separately.

The examples synthesize the task/data distinction in Munzner's nested model (see [visualization methods](methods.md)) with project-specific research requirements. They do not prescribe a specific estimator or claim validated application results.
