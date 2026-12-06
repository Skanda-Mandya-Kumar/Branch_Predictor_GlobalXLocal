module local_history #(parameter BITS=8)(input logic clk,reset,input logic [31:0] pc,output logic taken,output logic [BITS-1:0] pattern,input logic update,input logic [31:0] update_pc,input logic [BITS-1:0] update_pattern,input logic actual);
logic [BITS-1:0] lht [0:(1<<BITS)-1];
logic [1:0] pht [0:(1<<BITS)-1];
assign pattern=lht[pc[BITS+1:2]];
assign taken=pht[pattern][1];
always_ff @(posedge clk) begin
 if(reset)for(int i=0;i<(1<<BITS);i++)begin lht[i]<='0;pht[i]<=2'b01;end
 else if(update)begin
 lht[update_pc[BITS+1:2]]<=(lht[update_pc[BITS+1:2]]<<1)|{{(BITS-1){1'b0}},actual};
 if(actual&&pht[update_pattern]!=3)pht[update_pattern]<=pht[update_pattern]+1'b1;
 else if(!actual&&pht[update_pattern]!=0)pht[update_pattern]<=pht[update_pattern]-1'b1;
 end
end
endmodule
