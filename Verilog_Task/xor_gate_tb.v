`timescale 1ns/1ps

module xor_gate_tb();

    reg [3:0]values;
    wire y;

    wire y_ref;

    wire mismatch;

    xor_gate dut ( .values(values), .y(y));

    assign y_ref = values[0]^values[1]^values[2]^values[3];

    assign mismatch = (y_ref !== y);

    initial begin
        $dumpfile("xor_gate.vcd");
        $dumpvars(0,xor_gate_tb);

        for (integer i = 0; i<16; i = i+1)begin
            values = i;
            #10;
        end

        $finish;
    end

endmodule