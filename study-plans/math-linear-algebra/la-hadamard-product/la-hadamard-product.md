# Hadamard Product

Suppose a sensor grid records a value at every location and a second grid records which sensors are working. Multiplying corresponding entries lets each location keep or suppress its own measurement. This operation is the **Hadamard product**.

## One pair of entries per location

Let $A$ hold readings and $B$ hold a mask, with one for a working sensor and zero for a faulty one.

$$
A=\begin{pmatrix}3&8\\5&2\end{pmatrix}
\qquad B=\begin{pmatrix}1&0\\0&1\end{pmatrix}
$$

The result $C$ keeps the top-left and bottom-right measurements.

$$
C=\begin{pmatrix}3&0\\0&2\end{pmatrix}
$$

The two input matrices and the result all have the same shape. Changing one mask entry can affect only the corresponding output entry. A fractional mask could also scale a reading instead of deleting it.

## The identity depends on the operation

A matrix of all ones leaves every entry unchanged under the Hadamard product. The ordinary identity matrix has zeros away from the diagonal, so it erases those entries under this operation.

Ordinary matrix multiplication combines whole rows and columns. Multiplying $A$ by the identity matrix in that sense would preserve all four readings. This difference matters whenever a task uses both kinds of multiplication.

## Common mistakes to avoid

- **Summing each row of products** collapses a matrix into one number per row.
- **Assuming the inputs must be square** excludes rectangular grids that line up perfectly.