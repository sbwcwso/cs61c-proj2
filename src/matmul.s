.globl matmul

.text
# =======================================================
# FUNCTION: Matrix Multiplication of 2 integer matrices
# 	d = matmul(m0, m1)
# Arguments:
# 	a0 (int*)  is the pointer to the start of m0 
#	a1 (int)   is the # of rows (height) of m0
#	a2 (int)   is the # of columns (width) of m0
#	a3 (int*)  is the pointer to the start of m1
# 	a4 (int)   is the # of rows (height) of m1
#	a5 (int)   is the # of columns (width) of m1
#	a6 (int*)  is the pointer to the the start of d
# Returns:
#	None (void), sets d = matmul(m0, m1)
# Exceptions:
#   Make sure to check in top to bottom order!
#   - If the dimensions of m0 do not make sense,
#     this function terminates the program with exit code 72.
#   - If the dimensions of m1 do not make sense,
#     this function terminates the program with exit code 73.
#   - If the dimensions of m0 and m1 don't match,
#     this function terminates the program with exit code 74.
# =======================================================
matmul:

    # Error checks
    blez a1, error_m0_dimensions
    blez a2, error_m0_dimensions
    blez a4, error_m1_dimensions
    blez a5, error_m1_dimensions
    bne a2, a4, error_mismatched_dimensions

    # Prologue
    addi sp, sp, -40
    sw ra, 0(sp)
    sw s0, 4(sp)
    sw s1, 8(sp)
    sw s2, 12(sp)
    sw s3, 16(sp)
    sw s4, 20(sp)
    sw s5, 24(sp)
    sw s6, 28(sp)
    sw s7, 32(sp)
    sw s8, 36(sp)

    mv s0, a0          # s0 is the pointer to the row start of m0
    mv s1, a3          # s1 is the pointer to the column start of m1
    mv s2, a6          # s2 is the pointer to the current element of d
    mv s3, a2          # s3 is the length of vectors
    mv s4, a5          # s4 is the stride of columns vector in m1

    slli s5, a2, 2     # s5 is the offset of the row in m0
    mul s6, s5, a1
    add s6, s6, a0     # s6 is the boundary of s0

    slli s7, a5, 2
    add s7, s7, a3     # s7 is the boundary of s1

    mv s8, a3          # s8 is the start of m1

outer_loop_start:
    beq s0, s6, outer_loop_end

inner_loop_start:
    beq s1, s7, inner_loop_end
    mv a0, s0
    mv a1, s1
    mv a2, s3
    li a3, 1
    mv a4, s4
    jal dot
    sw a0, 0(s2)      # store the result in d
    addi s2, s2, 4    # move to the next element of d
    addi s1, s1, 4    # move to the next column of m1
    j inner_loop_start
inner_loop_end:
    mv s1, s8         # move to the start of m1
    add s0, s0, s5      # move to the next row of m0
    j outer_loop_start

outer_loop_end:
    # Epilogue
    lw ra, 0(sp)
    lw s0, 4(sp)
    lw s1, 8(sp)
    lw s2, 12(sp)
    lw s3, 16(sp)
    lw s4, 20(sp)
    lw s5, 24(sp)
    lw s6, 28(sp)
    lw s7, 32(sp)
    lw s8, 36(sp)
    addi sp, sp, 40
    
    
    ret

error_m0_dimensions:
    li a1, 72
    j exit2

error_m1_dimensions:
    li a1, 73
    j exit2

error_mismatched_dimensions:
    li a1, 74
    j exit2
