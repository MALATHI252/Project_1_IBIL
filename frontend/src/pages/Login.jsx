import './Login.css';
import api from '../services/api';
import { useState} from 'react';
import {Link,useNavigate} from 'react-router-dom';
function Login() {
    const[username,setUsername]=useState("");
    const[password,setPassword]=useState("");
    const[error,setError]=useState("");
    const navigate=useNavigate();
    function validateForm(){
        if (username.trim()===""&& password.trim()===""){
            setError("Please enter the username and password")
        return false;}
        if (username.trim()===""){
            setError("username is required")
        return false;}
        if(password.trim()===""){
            setError("password is required")
            return false;}
        if (password.length<6){
            setError(
                "password must contain atleast 6 characters"
            )
            return false;

        }
        return true;

    }
  
  
    async function handleLogin(e){
        e.preventDefault();
        setError("");
        if(!validateForm()){
            return;}
       
        try{
            const response=await api.post('login/',
                {
                    
                    username:username,
                    password:password
                });
            
            const data=response.data;
            // // Store JWT tokens in localStorage
            // localStorage.setItem('access', data.data.access);
            // localStorage.setItem('refresh', data.data.refresh);
            sessionStorage.setItem('access',data.data.access);
            
                setUsername("");
                 setPassword("");
                //  setError("");
                 navigate("/dashboard",{
                    state: {
                     username: data.data.username,
                     profile_image:data.data.profile_image
        }
                 });
                 }
            catch(err){
                const serverData=err.response?.data;
                if(serverData){
                    setError(serverData.message||
                        serverData.errors?.non_field_errors?.[0]||'Invalid username or password');
    }else{
        setError("Unable to connect to server");
    }
    }
 }
    return (
        <div className="login-container">
            <h2>LOGIN</h2>
            <form onSubmit={handleLogin}autoComplete='off'>
                <div className="form-group">
                    <label>Username:</label>
                    <input type="text" placeholder="Enter the username"  autoComplete='off'value={username}onChange={(e)=>setUsername(e.target.value)}/>
                </div>
                <div className='form-group'>
                    <label>Password:</label>
                    <input type="password" placeholder="Enter the password" autoComplete='off'value={password}onChange={(e)=>setPassword(e.target.value)}
                   />
                </div>
                {error && <p style={{color:'red'}}>{error}</p>}
                <button type="submit">Login</button>
                </form>
                <p> Don't have an account?
                    <Link to="/Register">Register</Link>
                </p> 
        </div>
    );
}

export default Login;