"""Straight rectangular channel model. Uses only Python 3 standard library.
Examples: python flow.py
          python flow.py --width 100 --height 50 --length 20 --flow 3 --mu 0.8
          python flow.py --width 1000 --height 100 --length 20 --flow 1 --line-id 500 --line-length 50
Units: um, um, mm, uL/min, mPa s. Line is ONE optional circular tube in series.
No port, taper, compliance, particle settling, cellular lining or membrane-flow model.
"""
import argparse
import math as m
from math import pi

def duct(width, height, length, flow, mu=1.0, rho=1000.0):
    """Widths in um, length in mm, Q in uL/min, mu in mPa s, rho in kg/m3.
    See Bruus rectangular Poiseuille series. The center stress is the midpoint
    of a wider wall, obtained by differentiating that series. The mean stress
    is the perimeter average from the axial force balance.
    """
    if not all(m.isfinite(x) and x>0 for x in [width,height,length,flow,mu,rho]):
        raise ValueError("Use positive finite values.")
    w,h = sorted((width*1e-6, height*1e-6),reverse=True)
    L, Q, eta = length*1e-3, flow*1e-9/60, mu*1e-3
    k=pi*w/(2*h)
    odd=range(1,402,2)
    F=1-192*h/(pi**5*w)*sum(m.tanh(n*k)/n**5 for n in odd)
    M=1-8/pi**2*sum((2*m.exp(-n*k)/(1+m.exp(-2*n*k)))/n**2 for n in odd)
    dp=12*eta*L*Q/(w*h**3*F)
    dh=2*w*h/(w+h)
    v=Q/(w*h)
    return dict(V_uL=w*h*L*1e9,Dh_um=dh*1e6,U_mm_s=v*1e3,
                t_s=L/v,dP_Pa=dp,Re=rho*v*dh/eta,
                mean_dyn_cm2=10*dp*dh/(4*L),center_dyn_cm2=10*dp*h*M/(2*L),
                feed_uL_h=60*flow)

def tube(diameter, length, flow, mu=1.0):
    if not all(m.isfinite(x) and x>0 for x in [diameter,length,flow,mu]):
        raise ValueError("Use positive finite tube parameters.")
    d,L,Q,eta=diameter*1e-6,length*1e-3,flow*1e-9/60,mu*1e-3
    V=pi*d*d*L/4
    return dict(tube_uL=V*1e9,tube_delay_s=V/Q,tube_drop_Pa=128*eta*L*Q/(pi*d**4))

def run():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawTextHelpFormatter)
    for key, unit,default in [('width','um',None),('height','um',None),('length','mm',None),
                             ('flow','uL/min',None),('mu','mPa s',1.),('rho','kg/m3',1000.),
                             ('line-id','um',None),('line-length','mm',None)]:
        p.add_argument('--'+key,type=float,default=default,help=unit)
    a=p.parse_args()
    args=[a.width,a.height,a.length,a.flow]
    if any(x is not None for x in args) and any(x is None for x in args):
        p.error('Set all of --width --height --length --flow or none for all cases.')
    if (a.line_id is None)!=(a.line_length is None):
        p.error('Set both --line-id and --line-length.')
    cases=[('Reference',1000,200,58.5,10),('A low',100,50,20,.5),('A mid',100,50,20,3),
           ('A high',100,50,20,5),('B/C',1000,100,20,1),('A square',100,100,20,10),
           ('Capillary',10,10,1,.006)] if a.width is None else [('Custom',*args)]
    print('Rigid, steady Newtonian model. No crossflow. mu = %g mPa s, rho = %g kg/m3.'%(a.mu,a.rho))
    try:
        for label,w,h,L,q in cases:
            ans=duct(w,h,L,q,a.mu,a.rho)
            print('\n%s | %g x %g um, L %g mm, Q %g uL/min'%(label,w,h,L,q))
            print('  '.join('%s=%.6g'%(k,v) for k,v in ans.items()))
            if ans['Re']>=1000: print('Check the fully developed laminar-flow assumption at this Re.')
            if a.line_id is not None:
                print('  '.join('%s=%.6g'%(k,v) for k,v in tube(a.line_id,a.line_length,q,a.mu).items()))
    except ValueError as error: p.error(str(error))

if __name__=='__main__': run()
