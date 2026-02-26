import { useState, useEffect } from 'react';
import axios from 'axios';
import { PlayCircle, StopCircle, Trash2, ArrowDownCircle } from 'lucide-react';

export default function Services() {
    const [services, setServices] = useState([]);

    useEffect(() => {
        fetchServices();
    }, []);

    const fetchServices = async () => {
        try {
            const res = await axios.get('http://localhost:8000/api/v1/services', {
                headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
            });
            setServices(res.data);
        } catch (error) {
            console.error(error);
        }
    };

    const availableServices = ['vsftpd', 'smbd', 'sshd', 'nfs-server'];

    return (
        <div className="space-y-6">
            <header className="flex justify-between items-center">
                <h1 className="text-3xl font-bold text-gray-900">Services Management</h1>
            </header>

            <div className="bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden">
                <ul className="divide-y divide-gray-100">
                    {availableServices.map((srvName) => {
                        const svc = services.find(s => s.service_name === srvName) || { service_name: srvName, is_installed: false, is_running: false };
                        return (
                            <li key={srvName} className="p-6 flex items-center justify-between hover:bg-gray-50 transition-colors">
                                <div>
                                    <h3 className="text-lg font-medium text-gray-900 uppercase">{srvName}</h3>
                                    <p className="text-sm text-gray-500">
                                        Status: {svc.is_installed ? (svc.is_running ? <span className="text-green-600 font-medium">Running</span> : <span className="text-red-500 font-medium">Stopped</span>) : "Not Installed"}
                                    </p>
                                </div>
                                <div className="flex gap-3">
                                    {!svc.is_installed ? (
                                        <button className="flex items-center gap-2 bg-blue-50 text-blue-700 px-4 py-2 rounded-lg font-medium hover:bg-blue-100 transition-colors">
                                            <ArrowDownCircle className="w-4 h-4" /> Install
                                        </button>
                                    ) : (
                                        <>
                                            {svc.is_running ? (
                                                <button className="flex items-center gap-2 bg-orange-50 text-orange-700 px-4 py-2 rounded-lg font-medium hover:bg-orange-100 transition-colors">
                                                    <StopCircle className="w-4 h-4" /> Stop
                                                </button>
                                            ) : (
                                                <button className="flex items-center gap-2 bg-green-50 text-green-700 px-4 py-2 rounded-lg font-medium hover:bg-green-100 transition-colors">
                                                    <PlayCircle className="w-4 h-4" /> Start
                                                </button>
                                            )}
                                            <button className="flex items-center gap-2 bg-red-50 text-red-700 px-4 py-2 rounded-lg font-medium hover:bg-red-100 transition-colors">
                                                <Trash2 className="w-4 h-4" /> Remove
                                            </button>
                                        </>
                                    )}
                                </div>
                            </li>
                        );
                    })}
                </ul>
            </div>
        </div>
    );
}
