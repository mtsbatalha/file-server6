export default function Dashboard() {
    return (
        <div className="space-y-6">
            <header className="flex justify-between items-center">
                <h1 className="text-3xl font-bold text-gray-900">System Dashboard</h1>
            </header>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex flex-col items-center justify-center h-48">
                    <p className="text-gray-500 mb-2">System Uptime</p>
                    <p className="text-4xl font-bold text-gray-900">99.9%</p>
                </div>
                <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex flex-col items-center justify-center h-48">
                    <p className="text-gray-500 mb-2">Active Services</p>
                    <p className="text-4xl font-bold text-blue-600">4</p>
                </div>
                <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex flex-col items-center justify-center h-48">
                    <p className="text-gray-500 mb-2">Total Users</p>
                    <p className="text-4xl font-bold text-indigo-600">12</p>
                </div>
            </div>
        </div>
    );
}
