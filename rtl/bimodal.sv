module bimodal #(parameter BITS=8)(input logic clk,reset,input logic [31:0] pc,output logic taken,input logic update,input logic [31:0] update_pc,input logic actual);
logic [1:0] counters [0:(1<<BITS)-1];
assign taken=counters[pc[BITS+1:2]][1];
always_ff @(posedge clk) begin
 if(reset) for(int i=0;i<(1<<BITS);i++) counters[i]<=2'b01;
 else if(update) begin
  if(actual && counters[update_pc[BITS+1:2]]!=3) counters[update_pc[BITS+1:2]]<=counters[update_pc[BITS+1:2]]+1'b1;
  else if(!actual && counters[update_pc[BITS+1:2]]!=0) counters[update_pc[BITS+1:2]]<=counters[update_pc[BITS+1:2]]-1'b1;
 end
end
endmodule
