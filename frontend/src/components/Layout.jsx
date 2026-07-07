import { Link } from 'react-router-dom';

export default function Layout({ children }) {
  return (
    <div className="layout">
      <header className="header">
        <h1>Original Video Factory</h1>
        <Link to="/">工作台</Link>
      </header>
      <main className="main">{children}</main>
    </div>
  );
}
