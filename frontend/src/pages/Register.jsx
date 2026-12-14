
import './Login.css';
import api from '../services/api';
import {Link,useNavigate} from 'react-router-dom';
import { useState } from 'react';
function Register(){
    const[username,setUsername]=useState("");
    const[email,setEmail]=useState("");
    const[password,setPassword]=useState("");
    const[confirmPassword,setConfirmPassword]=useState('');
    const[error,setError]=useState("");
    const [profileImage,setProfileImage] = useState(null);
    const navigate=useNavigate();
    function validateForm(){
        if(username.trim()===""){
            setError("username is required")
        return false;}
        if(username.trim().length<3){
            setError("username must be atleast 3 characters");
        return false;}
        if(email.trim()===""){
            setError("email is required");
        return false;}
        if (!/^[a-zA-z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-z]{2,}$/.test(email.trim())) {
            setError("Please enter a valid email address");
            return false;
        }
        if (password.trim() === "") {
            setError("Password is required");
            return false;
        }
        if (password.length < 6) {
            setError("Password must contain at least 6 characters");
            return false;
        }
        if (confirmPassword === "") {
            setError("Please confirm your password");
            return false;
        }
        if (password !== confirmPassword) {
            setError("Passwords do not match");
            return false;
        }
        if (!profileImage) {
            setError("Please select a profile image");
            return false;
        }
        if (!profileImage.type.startsWith("image/")) {
            setError("Please select a valid image file");
            return false;
        }
        return true;

    
    }

    async function handleSubmit(e){
        e.preventDefault();
        setError("");
        if (!validateForm()) {
            return;
        }
        
     
        try{
            const formData = new FormData();

            formData.append('username', username);
            formData.append('email', email);
            formData.append('password', password);
            formData.append('confirm_password', confirmPassword);
            formData.append('profile_image', profileImage);
            const response=await api.post('register/',
                formData
                
            );
            const data=response.data;
            
                alert(data.message || "Registration successful");
                   setUsername("");
                   setEmail("");
                   setPassword("");
                   setConfirmPassword("");
                   setProfileImage(null);
                navigate("/");
            }
            catch(err){
                const serverData=err.response?.data;
                const errors=serverData?.errors || serverData || {};
                setError(
                    errors?.username?.[0] ||
                    errors?.email?.[0] ||
                    errors?.password?.[0] ||
                    errors?.confirm_password?.[0] ||
                    errors?.profile_image?.[0] ||
                    errors?.non_field_errors?.[0] ||
                    serverData?.message ||
                  "Registration failed"
                );
         
        if(!err.response){
            setError("Unable to connect the server");
        }
    }
        }
        
    return(
        <div className="login-container">
        <h2>LOGIN</h2>
        <form onSubmit={handleSubmit}>
            <div className="form-group">
            <label>Username:</label>
            <input type="text" placeholder="Enter the username" 
            value={username} onChange={(e)=>setUsername(e.target.value)}/>
               </div>
               <div className="form-group"><label>Email:</label>
               <input type="email" placeholder="Enter the email"
               value={email}onChange={(e)=>setEmail(e.target.value)}/>
               </div>
               <div className="form-group">
                <label>Password:</label>
                <input type="password" placeholder="Enter the password" 
                value={password}onChange={(e)=>setPassword(e.target.value)}/>
               </div>
               <div className="form-group">
                <label>Confirm Password:</label>
                <input type="password" placeholder="Enter the confirm password"
                value={confirmPassword} onChange={(e)=>setConfirmPassword(e.target.value)
                
                }/>
               </div>
               <div className="form-group"><label>Profile Image:</label>
              <input type="file" accept="image/*" required onChange={(e) => setProfileImage(e.target.files[0])} />
               </div>
               {error && <p style={{color:'red'}}>{error}</p>}
               <button type="submit">Register</button>
        </form>
        <p>Already have an account?<Link to='/'>Login</Link></p>

         
        </div>
    );
}
export default Register;