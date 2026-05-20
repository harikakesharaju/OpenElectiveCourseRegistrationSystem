import React from 'react';

const Navbar = () => {
  return (
    <header style={headerStyle}>
      <img src="https://sis.jntuhceh.ac.in/student/css/home/images/logo.png" alt="Logo" style={logoStyle} />
      <h1 style={jntuhStyle}>JAWAHARLAL NEHRU TECHNOLOGICAL UNIVERSITY HYDERABAD</h1>
      <h2 style={h2Style}>University College of Engineering, Science & Technology Hyderabad</h2>
      <h3 style={h3Style}>Examination Branch</h3>
      <h5 style={h5Style}>Kukatpally, Hyderabad - 500 085, Telangana, India</h5>
      <h1 style={oeStyle}>ONLINE OPEN ELECTIVE COURSE REGISTRATION SYSTEM</h1>
      <hr style={thickBlueLineStyle} />
      <hr style={redLineStyle} />
    </header>
  );
};

// Inline styles
const headerStyle = {
  color: '#fff',
  padding: '20px',
  textAlign: 'center',
  position: 'relative',
  backgroundImage: 'url("https://sis.jntuhceh.ac.in/student/images/headerbg.jpg")',
  backgroundSize: 'cover',
  backgroundPosition: 'center',
};

const jntuhStyle = {
  color: 'red',
  textShadow: '2px 2px 4px rgba(0, 0, 0, 0.5)',
  paddingLeft: '150px',
  margin: '1px 0',
};

const h2Style = {
  color: 'purple',
  textShadow: '2px 2px 4px rgba(0, 0, 0, 0.5)',
  margin: '10px 0',
};

const h3Style = {
  color: 'black',
  textShadow: '2px 2px 4px rgba(0, 0, 0, 0.5)',
  margin: '10px 0',
};

const h5Style = {
  color: 'black',
  textShadow: '2px 2px 4px rgba(0, 0, 0, 0.5)',
  margin: '10px 0',
};

const oeStyle = {
  color: 'black',
  textShadow: '2px 2px 4px rgba(0, 0, 0, 0.5)',
  margin: '10px 0',
};

const thickBlueLineStyle = {
  borderTop: '25px solid rgb(31, 86, 125)',
  margin: 0,
  width: '100%',
};

const redLineStyle = {
  borderTop: '5px solid rgba(223, 9, 9, 0.781)',
  margin: 0,
  width: '100%',
};

const logoStyle = {
  width: '170px',
  height: '180px',
  position: 'absolute',
  top: '20px',
  left: '20px',
};

// Apply the body style globally
document.body.style.fontFamily = 'Verdana, Arial, Helvetica, sans-serif';
document.body.style.margin = '0';
document.body.style.padding = '0';

export default Navbar;