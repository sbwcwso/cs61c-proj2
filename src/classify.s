.globl classify

.text
classify:
    # =====================================
    # COMMAND LINE ARGUMENTS
    # =====================================
    # Args:
    #   a0 (int)    argc
    #   a1 (char**) argv
    #   a2 (int)    print_classification, if this is zero, 
    #               you should print the classification. Otherwise,
    #               this function should not print ANYTHING.
    # Returns:
    #   a0 (int)    Classification
    # Exceptions:
    # - If there are an incorrect number of command line args,
    #   this function terminates the program with exit code 89.
    # - If malloc fails, this function terminats the program with exit code 88.
    #
    # Usage:
    #   main.s <M0_PATH> <M1_PATH> <INPUT_PATH> <OUTPUT_PATH>

    li t0, 5
    bne a0, t0, error_args

    # Prologue
    addi sp, sp, -64        # For read_matrix, the rows at 52(sp), the columns at 56(sp)
    sw ra, 0(sp)
    sw s0, 4(sp)            # s0 store argv
    sw s1, 8(sp)            # s1 is the classification
    sw s2, 12(sp)           # s2 is the pointer to m0 matrix
    sw s3, 16(sp)           # s3 is the rows of m0
    sw s4, 20(sp)           # s4 is the columns of m0
    sw s5, 24(sp)           # s5 is the pointer to m1 matrix
    sw s6, 28(sp)           # s6 is the rows of m1
    sw s7, 32(sp)           # s7 is the columns of m1
    sw s8, 36(sp)           # s8 is the pointer to input matrix
    sw s9, 40(sp)           # s9 is the rows of input matrix and output matrix
    sw s10, 44(sp)          # s10 is the columns of input matrix
    sw s11, 48(sp)          # s11 is the pointer to intermediate matrix


    mv s0, a1
    sw a2, 60(sp)

	# =====================================
    # LOAD MATRICES
    # =====================================

    # Load pretrained m0
    lw a0, 4(s0)          # Load m0 path
    addi a1, sp, 52
    addi a2, sp, 56
    jal read_matrix
    mv s2, a0
    lw s3, 52(sp)
    lw s4, 56(sp)

    # Load pretrained m1
    lw a0, 8(s0)          # Load m1 path
    addi a1, sp, 52
    addi a2, sp, 56
    jal read_matrix
    mv s5, a0
    lw s6, 52(sp)
    lw s7, 56(sp)

    # Load input matrix
    lw a0, 12(s0)          # Load input path
    addi a1, sp, 52
    addi a2, sp, 56
    jal read_matrix
    mv s8, a0
    lw s9, 52(sp)
    lw s10, 56(sp)

    # =====================================
    # RUN LAYERS
    # =====================================

    # 1. LINEAR LAYER:    m0 * input

    mul a0, s3, s10
    slli a0, a0, 2
    jal malloc
    beq a0, x0, error_malloc
    mv s11, a0

    mv a0, s2          # m0
    mv a1, s3          # m0 rows
    mv a2, s4          # m0 columns
    mv a3, s8          # input
    mv a4, s9          # input rows
    mv a5, s10         # input columns
    mv a6, s11         # output
    jal matmul

    # 2. NONLINEAR LAYER: ReLU(m0 * input)

    mv a0, s11
    mul a1, s3, s10
    jal relu

    # 3. LINEAR LAYER:    m1 * ReLU(m0 * input)

    mul a0, s6, s10
    slli a0, a0, 2
    jal malloc
    beq a0, x0, error_malloc

    mv s9, a0          # change s9 pointer to the new output matrix
    mv a0, s5          # m1
    mv a1, s6          # m1 rows
    mv a2, s7          # m1 columns
    mv a3, s11         # ReLU(m0 * input)
    mv a4, s3          # ReLU(m0 * input) rows
    mv a5, s10         # ReLU(m0 * input) columns
    mv a6, s9          #
    jal matmul

    # =====================================
    # WRITE OUTPUT
    # =====================================
    # Write output matrix
    lw a0, 16(s0)         # output path
    mv a1, s9            # output matrix
    mv a2, s6            # output rows
    mv a3, s10            # output columns
    jal write_matrix

    # =====================================
    # CALCULATE CLASSIFICATION/LABEL
    # =====================================
    # Call argmax
    mv a0, s9          # output matrix
    mul a1, s6, s10
    jal argmax
    mv s1, a0         
    lw t0, 60(sp)   # load print_classification
    bne t0, x0, do_not_print

    # Print classification
    mv a1, s1
    jal print_int

    # Print newline afterwards for clarity
    li a1, '\n'
    jal print_char

do_not_print:

    # free intermediate matrices s11 and output matrix s2

    mv a0, s2
    jal free

    mv a0, s5
    jal free

    mv a0, s8
    jal free

    mv a0, s9
    jal free

    mv a0, s11
    jal free

    mv a0, s1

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
    lw s9, 40(sp)          
    lw s10, 44(sp)         
    lw s11, 48(sp)         

    addi sp, sp, 64        
    ret

error_malloc:
    li a1, 88
    j exit2

error_args:
    li a1, 89
    j exit2
