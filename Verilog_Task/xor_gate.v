module xor_gate(input [3:0]values, output y);

    assign y = values[0]^values[1]^values[2]^values[3];

endmodule