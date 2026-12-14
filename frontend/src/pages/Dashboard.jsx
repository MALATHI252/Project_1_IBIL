import "./Dashboard.css";
import{useLocation, useNavigate} from "react-router-dom";
import { useState, useEffect } from "react";
import api from "../services/api";

function Dashboard(){
   const navigate=useNavigate();
   const location=useLocation();
   const [username,setUsername]=useState("");
   const [email, setEmail] = useState("");
   const [error, setError] = useState("");
   const [loading, setLoading] = useState(true);
   const [profileImage,setProfileImage]=useState(location.state?.profile_image||null);
   useEffect(()=>{
    async function fetchDashboard(){
        try{
           
            const accessToken=sessionStorage.getItem('access');
            if(!accessToken){
                setError("Session expired.please login again");
                return;
            }
            const response=await api.get('dashboard/',{
                headers:{
                    Authorization:`Bearer ${accessToken}`
                }
            });
            const data = response.data;
            setUsername(data.data.username);
            setEmail(data.data.email);
            setProfileImage(data.data.profile_image || location.state?.profile_image || null);
        }catch(err){
            if(err.response?.status===401){
                setError("Session expired.please login again");
            }else{
                setError("Unable to load Dashboard");
            }
        }finally{
            setLoading(false);
        }
    }
    fetchDashboard();
   },[]);
   const handleLogout=async()=>{
    try{
        await api.post("logout/");
        // const response=await api.post("logout/");
        // console.log("Logout API:",response.data);
    }catch(err){
        console.log("Logout request failed:",err);
    }finally{
        sessionStorage.removeItem("access");
        // console.log("Access token after logout:",sessionStorage.getItem("access"));
        navigate("/",{replace:true});
    }
            // localStorage.removeItem('access');
            // localStorage.removeItem('refresh');
            //     navigate('/')
            };
            if (loading) {
        return <p>Loading dashboard...</p>;
    }

    if (error) {
        return (
            <div className="dashboard-container">
                <p style={{ color: "red" }}>{error}</p>
                <button onClick={handleLogout}>Go to Login</button>
            </div>
        );
    }

    return(
        <div className="dashboard-container">
            <div className="dashboard-card">
            <h1>Welcome to Dashboard!</h1>
            <h2>Welcome,{username}!</h2>
            <p>Email: {email}</p>
            {profileImage ?(<img src={profileImage}alt="profile"width="150" height="150"
            style={{borderRadius:"50%",objectFit:"cover"}}
            onError={() => console.log("Image URL failed:", profileImage)}/>):(
                <p>Profile image URL not received!</p>
            )}
            <button onClick={handleLogout}>Logout</button>
 </div>
 </div>
    );
}
export default Dashboard;