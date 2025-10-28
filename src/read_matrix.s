.globl read_matrix

.text
# ==============================================================================
# FUNCTION: Allocates memory and reads in a binary file as a matrix of integers
#
# FILE FORMAT:
#   The first 8 bytes are two 4 byte ints representing the # of rows and columns
#   in the matrix. Every 4 bytes afterwards is an element of the matrix in
#   row-major order.
# Arguments:
#   a0 (char*) is the pointer to string representing the filename
#   a1 (int*)  is a pointer to an integer, we will set it to the number of rows
#   a2 (int*)  is a pointer to an integer, we will set it to the number of columns
# Returns:
#   a0 (int*)  is the pointer to the matrix in memory
# Exceptions:
# - If malloc returns an error,
#   this function terminates the program with error code 88.
# - If you receive an fopen error or eof, 
#   this function terminates the program with error code 90.
# - If you receive an fread error or eof,
#   this function terminates the program with error code 91.
# - If you receive an fclose error or eof,
#   this function terminates the program with error code 92.
# ==============================================================================
read_matrix:

    # Prologue
    addi sp, sp, -40        # The rows at 32(sp), the columns at 36(sp) 
    sw ra, 0(sp)
    sw s0, 4(sp)            # s0 is the pointer to file descriptor
    sw s1, 8(sp)            # s1 is the pointer to numbers of rows 
    sw s2, 12(sp)           # s2 is the pointer to numbers of columns
    sw s3, 16(sp)           # s3 is the pointer to the matrix buffer
    sw s4, 20(sp)           # s4 is the byte length of matrix buffer
    sw s5, 24(sp)           # matrix rows
    sw s6, 28(sp)           # matrix columns
    
    mv s1, a1
    mv s2, a2

    # open file
    mv a1, a0
    li a2, 0
    jal fopen
    blt a0, x0, error_fopen
    mv s0, a0

    # read rows and columns
    li s5, 8              # for temporal use

    mv a1, s0
    addi a2, sp, 32
    mv a3, s5
    jal fread
    bne a0, s5, error_fread

    lw s5, 32(sp)          # t0 = rows
    lw s6, 36(sp)          # t1 = columns

    # malloc space for matrix buffer
    mul s4, s5, s6
    slli s4, s4, 2          # s4 = rows * columns * 4
    mv a0, s4
    jal malloc
    beq a0, x0, error_malloc
    mv s3, a0

    # read matrix
    mv a1, s0
    mv a2, s3
    mv a3, s4
    jal fread
    bne a0, s4, error_fread

    # close file
    mv a1, s0
    jal fclose
    bne a0, x0, error_fclose

    mv a0, s3             # the pointer to the matrix in memory
    sw s5, 0(s1)          # store rows
    sw s6, 0(s2)          # store columns

    # Epilogue
    lw ra, 0(sp)
    lw s0, 4(sp)            
    lw s1, 8(sp)            
    lw s2, 12(sp)           
    lw s3, 16(sp)           
    lw s4, 20(sp)           
    lw s5, 24(sp)           
    lw s6, 28(sp)         

    addi sp, sp, 40


    ret

error_malloc:
    li a1, 88
    j exit2

error_fopen:
    li a1, 90
    j exit2

error_fread:
    li a1, 91
    j exit2

error_fclose:
    li a1, 92
    j exit2
    