.globl dot

.text
# =======================================================
# FUNCTION: Dot product of 2 int vectors
# Arguments:
#   a0 (int*) is the pointer to the start of v0
#   a1 (int*) is the pointer to the start of v1
#   a2 (int)  is the length of the vectors
#   a3 (int)  is the stride of v0
#   a4 (int)  is the stride of v1
# Returns:
#   a0 (int)  is the dot product of v0 and v1
# Exceptions:
# - If the length of the vector is less than 1,
#   this function terminates the program with error code 75.
# - If the stride of either vector is less than 1,
#   this function terminates the program with error code 76.
# =======================================================
dot:
    blez a2, error_length
    blez a3, error_stride
    blez a4, error_stride

    li t0, 0            # t0 = 0, loop counter
    mv t1, a0           # t1 is the pointer to the current element of v0
    mv t2, a1           # t2 is the pointer to the current element of v1
    slli a3, a3, 2      # a3 = a3 * 4
    slli a4, a4, 2      # a4 = a4 * 4

    mul a2, a2, a3
    add a2, a2, a0      # The boundary of the vector v0

    li a0, 0            # a0 = 0, dot product

loop_start:
    beq t1, a2, loop_end
    lw t3, 0(t1)
    lw t4, 0(t2)
    mul t5, t3, t4
    add a0, a0, t5
    add t1, t1, a3      # move to next element of v0
    add t2, t2, a4      # move to next element of v1
    j loop_start        # repeat loop

loop_end:
    ret

error_length:
    li a1, 75
    j exit2

error_stride:
    li a1, 76
    j exit2