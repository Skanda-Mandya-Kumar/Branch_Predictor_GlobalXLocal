#include "btb.hpp"
#include "ras.hpp"
#include "spec_history.hpp"
#include "perceptron.hpp"
#include "loop_predictor.hpp"
#include <stdexcept>
void check(bool b){if(!b)throw std::runtime_error("failed");}
int main(){BTB b(1,2);b.update(0,8);b.update(4,12);check(b.lookup(0)==8);b.update(8,16);check(!b.lookup(4));RAS r;r.push(4);auto s=r.checkpoint();r.push(8);r.restore(s);check(r.pop()==4);SpecHistory h(4);auto a=h.predict(false);auto z=h.predict(true);check(h.resolve(a,true)==std::vector<unsigned>{z});check(h.history()==1);Perceptron p;auto t=p.predict(0);p.update(t,true);LoopPredictor l;l.update(0,true);l.update(0,false);}
