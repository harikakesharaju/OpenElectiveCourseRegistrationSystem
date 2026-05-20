// import React, { useState } from 'react';
// import axios from 'axios';
// import { useNavigate, useParams } from 'react-router-dom';
// import './Login.css'; // Import your CSS file

// function Login() {
//   const navigate = useNavigate();
//   const { role } = useParams();
//   const [hallTicketNumber, setHallTicketNumber] = useState('');
//   const [password, setPassword] = useState('');

//   const handleLogin = async (e) => {
//     e.preventDefault();
//     try {
//       if (role === "student") {
//         const response = await axios.post('http://localhost:5000/stulogin', {
//           hallTicketNumber,
//           password
//         });

//         if (response.data.success) {
//           const student = response.data.student;
//           console.log('Login successful. Student details:', student);

//           // Store student's hall ticket number and password in local storage
//           localStorage.setItem('openele', JSON.stringify({ hallTicketNumber: student.hallTicketNumber, password, semester: student.semester }));

//           navigate("/student"); // Ensure you are using the correct navigate function
//         } else {
//           console.log('Login failed:', response.data.message);
//         }
//       } else if (role === "faculty") {
//         const response = await axios.post('http://localhost:5000/faclogin', {
//           email: hallTicketNumber,
//           password
//         });

//         if (response.data.success) {
//           const faculty = response.data.faculty;
//           console.log('Login successful. Faculty details:', faculty);

//           // Store faculty's email and password in local storage
//           localStorage.setItem('openele', JSON.stringify({ email: faculty.email, password }));

//           navigate("/faculty"); // Ensure you are using the correct navigate function
//         } else {
//           console.log('Login failed:', response.data.message);
//         }
//       }
//     } catch (error) {
//       console.error('Error logging in:', error.message);
//       alert('Failed to login. Please try again.');
//     }
//   };

//   return (
//     <div className="login-container">
//       <h2>Login</h2>
//       <form onSubmit={handleLogin}>
//         <div>
//           <label htmlFor="hallTicketNumber">Hall Ticket Number:</label>
//           <input
//             type="text"
//             id="hallTicketNumber"
//             value={hallTicketNumber}
//             onChange={(e) => setHallTicketNumber(e.target.value)}
//           />
//         </div>
//         <div>
//           <label htmlFor="password">Password:</label>
//           <input
//             type="password"
//             id="password"
//             value={password}
//             onChange={(e) => setPassword(e.target.value)}
//           />
//         </div>
//         <button type="submit">Login</button>
//       </form>
//     </div>
//   );
// }

// export default Login;


import React, { useState } from 'react';
import axios from 'axios';
import { useNavigate, useParams } from 'react-router-dom';

function Login() {
  const navigate=useNavigate()
  const {role}=useParams()
  const [hallTicketNumber, setHallTicketNumber] = useState('');
  const [password, setPassword] = useState('');

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      if(role=="student"){
        const response = await axios.post('http://localhost:5000/stulogin', {
        hallTicketNumber,
        password
      });
  
      if (response.data.success) {
        const student = response.data.student;
        console.log('Login successful. Student details:', student);

        // Store student's hall ticket number and password in local storage
        localStorage.setItem('openele', JSON.stringify({ hallTicketNumber: student.hallTicketNumber, password, semester: student.semester }));
        const storedData = JSON.parse(localStorage.getItem('openele'));
        console.log('Stored Data after login:', storedData);

        navigate("/student"); // Ensure you are using the correct navigate function
      } else {
        console.log('Login failed:', response.data.message);
      }
    }
    else if(role=="faculty"){
      const response = await axios.post('http://localhost:5000/faclogin', {
        email:hallTicketNumber,
        password
      });
  
      if (response.data.success) {
        const faculty = response.data.faculty;
        console.log('Login successful. faculty details:', faculty);

        // Store student's hall ticket number and password in local storage
        localStorage.setItem('openele', JSON.stringify({ email: faculty.email, password }));

        navigate("/faculty"); // Ensure you are using the correct navigate function
      } else {
        console.log('Login failed:', response.data.message);
      }
    }
      } catch (error) {
        console.error('Error logging in:', error.message);
        alert('Failed to login. Please try again.');
      }
      
  };


  

  return (
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%', backgroundColor: '#f0f0f0' ,"padding":"2% 0%"}}>
  <div style={{ backgroundColor: '#fff', padding: '20px 25px', borderRadius: '8px', boxShadow: '0 4px 8px rgba(0, 0, 0, 0.1)', width: '300px' }}>
    <h2 style={{ textAlign: 'center', marginBottom: '20px' }}>Login</h2>
    <form onSubmit={handleLogin}>
      <div style={{ marginBottom: '15px' }}>
        <label htmlFor="hallTicketNumber" style={{ display: 'block', marginBottom: '5px' }}>Hall Ticket Number:</label>
        <input
          type="text"
          id="hallTicketNumber"
          value={hallTicketNumber}
          onChange={(e) => setHallTicketNumber(e.target.value)}
          style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #ccc' }}
        />
      </div>
      <div style={{ marginBottom: '15px' }}>
        <label htmlFor="password" style={{ display: 'block', marginBottom: '5px' }}>Password:</label>
        <input
          type="password"
          id="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #ccc' }}
        />
      </div>
      <button type="submit" style={{ width: '100%', padding: '10px', backgroundColor: '#007bff', color: '#fff', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>Login</button>
    </form>
  </div>
</div>

  );
}

export default Login;