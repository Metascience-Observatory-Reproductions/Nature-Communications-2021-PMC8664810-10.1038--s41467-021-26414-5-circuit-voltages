% Same recipe as replay.py in MATLAB / GNU Octave: default Mersenne Twister (seed 5489).
% One draw per sheet row 4..103: noise = 0.0001 + 0.0009*rand, shared by the three columns of a block.
% SS block uses draws 206..305 (1-based) of the stream, ST block draws 306..405.
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
r = rand(405, 1);
noiseSS = 0.0001 + 0.0009 * r(206:305);
noiseST = 0.0001 + 0.0009 * r(306:405);

T = dlmread('Nature-Communications-2021-PMC8664810-10.1038--s41467-021-26414-5-circuit-voltages.csv', ',', 1, 0);
% columns: sheet_row, SS freq, SS corner, SS edge, SS bulk, ST freq, ST corner, ST edge, ST bulk
cols = {[3 4 5], noiseSS; [7 8 9], noiseST};
expected = [52 57 59 43 54 73];
tol = 1e-15;
names = {'SS corner', 'SS edge', 'SS bulk', 'ST corner', 'ST edge', 'ST bulk'};
k = 0; nEq = 0; nExp = sum(expected); nAbove = 0; nBelow = 0;
for b = 1:2
  for j = cols{b, 1}
    k = k + 1;
    d = T(:, j) - cols{b, 2};
    eq = abs(d) <= tol;
    nAbove = nAbove + sum(d > tol); nBelow = nBelow + sum(d < -tol);
    fprintf('%-10s equal to the row''s draw: %3d of 100 (expected %d)\n', names{k}, sum(eq), expected(k));
    if sum(eq) == expected(k), nEq = nEq + sum(eq); end
  end
end
fprintf('%d of %d expected cells equal to the generated draw in MATLAB/Octave (%d other cells above their row''s draw, %d below).\n', nEq, nExp, nAbove, nBelow);
