#pragma once
#include "counter.hpp"
#include "history.hpp"
#include <vector>
#include <string>
enum class Mode { Bimodal, Local, Global, Gshare, Tournament };
struct Prediction {unsigned pc,local,global,choice;bool l,g,taken;};
class Predictor {
 unsigned mask,ghr=0; std::vector<unsigned> lht;
 std::vector<Counter> bim,lp,gp,chooser;
 Mode mode;
public:
 Predictor(Mode m,unsigned bits=8):mask(history_mask(bits)),lht(mask+1),bim(mask+1),lp(mask+1),gp(mask+1),chooser(mask+1),mode(m){}
 Prediction predict(std::uint64_t pc)const{
 unsigned p=(pc>>2)&mask,l=lht[p],g=mode==Mode::Global?ghr:(p^ghr);
 bool a=lp[l].predict(),b=gp[g].predict(),t=false;
 switch(mode){case Mode::Bimodal:t=bim[p].predict();break;case Mode::Local:t=a;break;case Mode::Global:case Mode::Gshare:t=b;break;case Mode::Tournament:t=chooser[p].predict()?b:a;break;}
 return {p,l,g,p,a,b,t};}
 void train(Prediction x,bool actual){bim[x.pc].train(actual);lp[x.local].train(actual);gp[x.global].train(actual);if(x.l!=x.g)chooser[x.choice].train(x.g==actual);lht[x.pc]=shift_history(lht[x.pc],actual,mask);ghr=shift_history(ghr,actual,mask);}
};
