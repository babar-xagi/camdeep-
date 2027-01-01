<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet } from '#lib/api';
	import { fetchMe, getToken, type User } from '#lib/auth';

	type Dashboard = {
		student: { roll_number: string; grade: string; school: string; status: string } | null;
		enrollments: { program: string; skill: string; progress_percentage: number; status: string }[];
		certificates: { certificate_id: string; title: string; status: string }[];
	};

	let user = $state<User | null>(null);
	let dashboard = $state<Dashboard | null>(null);
	let error = $state('');

	onMount(async () => {
		if (!getToken()) {
			window.location.href = '/login';
			return;
		}
		try {
			user = await fetchMe();
			dashboard = await apiGet<Dashboard>('/me/dashboard');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load your profile.';
		}
	});
</script>

<section class="mx-auto max-w-3xl px-4 py-16">
	<h1 class="text-4xl">Your profile</h1>
	{#if error}<p class="mt-6 text-red-700">{error}</p>{/if}
	{#if user}
		<div class="mt-8 rounded-2xl border border-navy/10 bg-white p-6">
			<p class="text-2xl font-semibold">{user.full_name}</p>
			<p class="text-navy/70">{user.email}</p>
			<p class="mt-2 text-sm uppercase tracking-wide text-blue">{user.role_label}</p>
		</div>
	{/if}
	{#if dashboard?.student}
		<div class="mt-6 rounded-2xl bg-sand p-6">
			<h2 class="text-2xl">Student record</h2>
			<p class="mt-2">{dashboard.student.school} · Grade {dashboard.student.grade}</p>
			<p>Roll number: {dashboard.student.roll_number}</p>
		</div>
		<div class="mt-6 space-y-3">
			{#each dashboard.enrollments as enrollment}
				<div class="rounded-xl border border-navy/10 p-4">
					<p class="font-semibold">{enrollment.program}</p>
					<p class="text-sm text-navy/70">{enrollment.skill} · {enrollment.progress_percentage}% · {enrollment.status}</p>
				</div>
			{/each}
		</div>
		{#if dashboard.certificates.length}
			<h2 class="mt-8 text-2xl">Certificates</h2>
			{#each dashboard.certificates as certificate}
				<a class="mt-3 block font-semibold text-blue" href={`/certificates?id=${certificate.certificate_id}`}>
					{certificate.title}
				</a>
			{/each}
		{/if}
	{/if}
</section>
