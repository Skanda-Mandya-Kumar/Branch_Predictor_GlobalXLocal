module tb_bimodal;
logic clk=0,reset=1,update=0,actual=0,taken;
logic [31:0] pc=0,update_pc=0;
bimodal #(.BITS(2)) dut(.*);
always #5 clk=~clk;
initial begin
 @(negedge clk);reset=0;
 if(taken!==0)$fatal(1,"initial");
 update=1;actual=1;
 @(negedge clk);if(taken!==1)$fatal(1,"taken");
 @(negedge clk);actual=0;
 @(negedge clk);if(taken!==1)$fatal(1,"hysteresis");
 @(negedge clk);if(taken!==0)$fatal(1,"not taken");
 $finish;
end
endmodule
