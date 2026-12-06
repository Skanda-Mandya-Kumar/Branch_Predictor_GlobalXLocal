module gshare #(parameter BITS=8)(input logic clk,reset,input logic [31:0] pc,output logic taken,output logic [BITS-1:0] index,input logic update,input logic [BITS-1:0] update_index,input logic actual);
logic [BITS-1:0] ghr;
logic [1:0] counters [0:(1<<BITS)-1];
assign index=pc[BITS+1:2]^ghr;
assign taken=counters[index][1];
always_ff @(posedge clk) begin
 if(reset) begin ghr<='0;for(int i=0;i<(1<<BITS);i++) counters[i]<=2'b01;end
 else if(update) begin
  ghr<=(ghr<<1)|{{(BITS-1){1'b0}},actual};
  if(actual && counters[update_index]!=3)counters[update_index]<=counters[update_index]+1'b1;
  else if(!actual && counters[update_index]!=0)counters[update_index]<=counters[update_index]-1'b1;
 end
end
endmodule
