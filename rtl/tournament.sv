module tournament #(parameter BITS=8)(input logic clk,reset,input logic [31:0] pc,output logic taken,local_taken,global_taken,output logic [BITS-1:0] local_index,global_index,input logic update,input logic [31:0] update_pc,input logic [BITS-1:0] update_local,update_global,input logic old_local,old_global,actual);
logic [1:0] chooser [0:(1<<BITS)-1];
local_history #(.BITS(BITS)) l(clk,reset,pc,local_taken,local_index,update,update_pc,update_local,actual);
gshare #(.BITS(BITS)) g(clk,reset,pc,global_taken,global_index,update,update_global,actual);
assign taken=chooser[pc[BITS+1:2]][1]?global_taken:local_taken;
always_ff @(posedge clk)begin
 if(reset)for(int i=0;i<(1<<BITS);i++)chooser[i]<=2'b01;
 else if(update&&old_local!=old_global)begin
 if(old_global==actual&&chooser[update_pc[BITS+1:2]]!=3)chooser[update_pc[BITS+1:2]]<=chooser[update_pc[BITS+1:2]]+1'b1;
 else if(old_local==actual&&chooser[update_pc[BITS+1:2]]!=0)chooser[update_pc[BITS+1:2]]<=chooser[update_pc[BITS+1:2]]-1'b1;
 end
end
endmodule
