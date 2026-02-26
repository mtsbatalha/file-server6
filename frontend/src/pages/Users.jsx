import { useState, useEffect } from 'react';
import axios from 'axios';
import { UserPlus } from 'lucide-react';

export default function Users() {
    const [users, setUsers] = useState([]);

    useEffect(() => {
        fetchUsers();
    }, []);

    const fetchUsers = async () => {
        try {
            const res = await axios.get('http://localhost:8000/api/v1/users/system-accounts', {
                headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
            });
            setUsers(res.data);
        } catch (error) {
            console.error(error);
        }
    };

    return (
        <div className="space-y-6">
            <header className="flex justify-between items-center">
                <h1 className="text-3xl font-bold text-gray-900">System Users</h1>
                <button className="flex items-center gap-2 bg-blue-600 text-white px-5 py-2.5 rounded-xl font-medium hover:bg-blue-700 transition-all shadow-sm hover:shadow-md">
                    <UserPlus className="w-5 h-5" /> Add User
                </button>
            </header>

            <div className="bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden">
                <table className="w-full text-left">
                    <thead className="bg-gray-50 border-b border-gray-100">
                        <tr>
                            <th className="p-4 text-sm font-semibold text-gray-600">Username</th>
                            <th className="p-4 text-sm font-semibold text-gray-600">Home Directory</th>
                            <th className="p-4 text-sm font-semibold text-gray-600">Quota (MB)</th>
                            <th className="p-4 text-sm font-semibold text-gray-600 text-right">Actions</th>
                        </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-100">
                        {users.length === 0 ? (
                            <tr>
                                <td colSpan="4" className="p-8 text-center text-gray-500">No users found. Create one.</td>
                            </tr>
                        ) : (
                            users.map(u => (
                                <tr key={u.id} className="hover:bg-gray-50/50 transition-colors">
                                    <td className="p-4 font-medium text-gray-900">{u.username}</td>
                                    <td className="p-4 text-gray-600">{u.home_dir}</td>
                                    <td className="p-4 text-gray-600">{u.quota_limit_mb === 0 ? 'Unlimited' : u.quota_limit_mb}</td>
                                    <td className="p-4 text-right">
                                        <button className="text-blue-600 font-medium hover:text-blue-800 transition-colors text-sm">Edit</button>
                                    </td>
                                </tr>
                            ))
                        )}
                    </tbody>
                </table>
            </div>
        </div>
    );
}
