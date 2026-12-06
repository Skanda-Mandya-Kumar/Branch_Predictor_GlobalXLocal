#pragma once
#include <vector>
#include <algorithm>
#include <stdexcept>
#include <cstdlib>
#include <cstdint>
class Perceptron{
 std::vector<std::vector<int>> w;std::vector<int> h;int theta;
public:
 struct Token{unsigned i;std::vector<int> x;int y;};
 Perceptron(unsigned n=128,unsigned len=24):w(n,std::vector<int>(len+1)),h(len,-1),theta(int(1.93*len+14)){if(!n||!len)throw std::invalid_argument("geometry");}
 Token predict(std::uint64_t pc)const{unsigned i=(pc>>2)%w.size();std::vector<int>x{1};x.insert(x.end(),h.begin(),h.end());int y=0;for(unsigned j=0;j<x.size();++j)y+=x[j]*w[i][j];return {i,x,y};}
 void update(const Token& p,bool taken){int t=taken?1:-1;if((p.y>=0)!=taken||std::abs(p.y)<=theta)for(unsigned j=0;j<p.x.size();++j)w[p.i][j]=std::clamp(w[p.i][j]+t*p.x[j],-127,127);h.insert(h.begin(),t);h.pop_back();}
};
