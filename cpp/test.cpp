#include "predictor.hpp"
#include <stdexcept>
void check(bool ok){if(!ok)throw std::runtime_error("test failed");}
int main(){Counter c; c.train(true);check(c.value==2);c.train(true);c.train(true);check(c.value==3);c.train(false);check(c.value==2);for(auto m:{Mode::Local,Mode::Global,Mode::Gshare,Mode::Tournament}){Predictor p(m,4);for(unsigned i=0;i<1000;++i){bool t=i%4!=3;auto x=p.predict(0x100);if(i>=100)check(x.taken==t);p.train(x,t);}}}
