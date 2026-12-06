#include "predictor.hpp"
#include <iostream>
#include <array>
int main(){std::array<Mode,5> modes{Mode::Bimodal,Mode::Local,Mode::Global,Mode::Gshare,Mode::Tournament};const char* names[]={"bimodal","local","global","gshare","tournament"};for(unsigned j=0;j<modes.size();++j){Predictor p(modes[j]);unsigned correct=0;for(unsigned i=0;i<1000;++i){bool actual=i%4!=3;auto x=p.predict(0x100);correct+=x.taken==actual;p.train(x,actual);}std::cout<<names[j]<<","<<correct<<",1000\n";}}
