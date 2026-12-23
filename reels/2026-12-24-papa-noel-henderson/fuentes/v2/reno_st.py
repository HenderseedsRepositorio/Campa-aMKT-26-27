# renos parados: cuatro poses quietas (indices 20..23)
from reno import *
Z=dict(np.load(S+'reno.npz'));N=list(Z['N'])
V=[dict(cuello=(7,5,0),cabeza=(-3,7,0),br1L=3,br1R=-3,pt1L=-3,pt1R=2),
   dict(cuello=(-7,-9,0),cabeza=(4,-12,-3),br1L=14,br2L=30,br3L=-66,br4L=-30,pt1R=-3),
   dict(cuello=(2,13,0),cabeza=(0,17,4),br1R=3,br1L=-2,pt1L=3,pt1R=-4),
   dict(cuello=(10,-7,0),cabeza=(-6,-9,0),br1L=2,br1R=-3,pt1L=-2,pt1R=3)]
M=[fk(B,a,(0,0,0),0) for a in V]
Z['MR']=np.concatenate([Z['MR'][:20],A([[m[k][0] for k in N] for m in M])]);Z['MT']=np.concatenate([Z['MT'][:20],A([[m[k][1] for k in N] for m in M])]);np.savez(S+'reno_st.npz',**Z);print('parados',Z['MR'].shape)
