.globl relu

.text
# ==============================================================================
# FUNCTION: Performs an inplace element-wise ReLU on an array of ints
# Arguments:
# 	a0 (int*) is the pointer to the array
#	a1 (int)  is the # of elements in the array
# Returns:
#	None
# Exceptions:
# - If the length of the vector is less than 1,
#   this function terminates the program with error code 78.
# ==============================================================================
relu:
    # Prologue
    li t1, 0            # t1 = 0, loop counter
    mv t2, a0           # t2 is the pointer to the current element
    blez a1, error      # The length of the vector is less than 1, exit with error code 78
loop_start:
    beq t1, a1, loop_end
    lw t4, 0(t2)
    bge t4, x0, loop_continue 
    sw x0, 0(t2) 
loop_continue:
    addi t1, t1, 1      # increment loop counter
    addi t2, t2, 4      # move to next element
    j loop_start        # repeat loop
loop_end:
    # Epilogue
	ret

error:
    li a1, 78 
    j exit2             # exit with error code 78
