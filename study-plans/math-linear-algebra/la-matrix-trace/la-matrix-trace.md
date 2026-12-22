# Matrix Trace

The trace of a square matrix adds the entries that pair each coordinate with itself. In a covariance matrix, the diagonal records the variance of each feature. Its trace therefore measures the total variance across features.

## The main diagonal

Consider a matrix $A$ with two rows and two columns.

$$
A=\begin{pmatrix}4&1\\1&9\end{pmatrix}
$$

The diagonal from the top left to the bottom right contains 4 and 9. The trace is $4+9=13$. The two off-diagonal ones describe how the variables vary together and contribute nothing to this sum.

For a square matrix of size $n$, there are exactly $n$ entries whose row and column positions match. The trace is a single number even when the matrix is large.

## Trace and total variation

Imagine rotating the coordinate axes of a cloud of points without stretching the cloud. The individual feature variances can change, but their total stays fixed. This makes trace a useful check when comparing the original features with all the principal components later in the sheet.

The trace is also defined for matrices that are unrelated to covariance. In that setting it can be negative. A diagonal containing $-3$ and $1$ gives a trace of $-2$.

## Common mistakes to avoid

- **Using the opposite diagonal** pairs different coordinates in the two-dimensional example.
- **Taking absolute values** prevents negative diagonal entries from cancelling positive ones.
- **Averaging the diagonal** gives the trace divided by the matrix size.