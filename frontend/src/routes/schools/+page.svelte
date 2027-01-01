<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet } from '#lib/api';

	type School = {
		slug: string;
		name: string;
		description: string | null;
		city: string;
		state_province: string;
		principal_name: string;
		total_students: number;
		established_year: number | null;
	};

	let schools = $state<School[]>([]);
	let error = $state('');
	let loaded = $state(false);

	onMount(async () => {
		try {
			schools = await apiGet<School[]>('/schools');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load schools.';
		} finally {
			loaded = true;
		}
	});
</script>

<section class="page">
	<p class="eyebrow">Partnerships</p>
	<h1 class="mt-4 text-5xl md:text-6xl">Partner schools</h1>
	<p class="lede">Schools appear here when the partnership is active and the MOU is signed.</p>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	{#if loaded && !schools.length && !error}
		<p class="card mt-10 p-8">No partner schools are public yet.</p>
	{/if}
	<div class="mt-10 grid gap-5 md:grid-cols-2">
		{#each schools as school}
			<a href={`/schools/${school.slug}`} class="card card-hover p-6">
				<p class="eyebrow">MOU signed</p>
				<h2 class="mt-4 text-2xl">{school.name}</h2>
				<p class="text-sm text-navy/55">{school.city}, {school.state_province}</p>
				<p class="mt-3 text-navy/70">{school.description}</p>
				<p class="mt-4 text-sm font-semibold">Principal: {school.principal_name}</p>
			</a>
		{/each}
	</div>
</section>
