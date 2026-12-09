import {Router} from 'express';import {authenticate,requireRole,asyncRoute} from '../middleware';import {AuthedRequest} from '../types';
const r=Router();r.use(authenticate,requireRole('ADMIN','HR_OFFICER','MANAGER'));
async function proxy(req:AuthedRequest,res:any,path:string){const response=await fetch(`${process.env.ANALYTICS_URL||'http://localhost:8018'}${path}`,{headers:{authorization:req.headers.authorization||''},signal:AbortSignal.timeout(8000)});const data=await response.json().catch(()=>({}));if(!response.ok)return res.status(response.status).json({error:{code:'ANALYTICS_UNAVAILABLE',message:'Analytics could not complete this request'}});return res.json(data);}
r.get('/headcount',asyncRoute(async(req:AuthedRequest,res)=>proxy(req,res,'/analytics/headcount')));
r.get('/attendance',asyncRoute(async(req:AuthedRequest,res)=>{const q=new URLSearchParams({start:String(req.query.start||''),end:String(req.query.end||'')});return proxy(req,res,`/analytics/attendance?${q}`);}));
r.get('/leave-utilization',asyncRoute(async(req:AuthedRequest,res)=>proxy(req,res,`/analytics/leave-utilization?year=${encodeURIComponent(String(req.query.year||new Date().getFullYear()))}`)));
r.get('/hiring-attrition',asyncRoute(async(req:AuthedRequest,res)=>proxy(req,res,`/analytics/hiring-attrition?year=${encodeURIComponent(String(req.query.year||new Date().getFullYear()))}`)));
export default r;
